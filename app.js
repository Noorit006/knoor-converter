// K.Noor Converter: converts video/audio in the browser with ffmpeg.wasm. Nothing is uploaded.
import { FFmpeg } from './vendor/ffmpeg/index.js';

const CORE_JS = new URL('vendor/core/ffmpeg-core.js', import.meta.url).href;
// 32 MB engine comes from jsDelivr's free global CDN (Cloudflare Pages allows 25 MB per file)
const CORE_WASM = 'https://cdn.jsdelivr.net/npm/@ffmpeg/core@0.12.10/dist/esm/ffmpeg-core.wasm';
const WASM_SIZE = 32232419;
// interface text: translated pages put their strings in window.KNC_STR (keyed by the English text)
const STR = window.KNC_STR || {};
const T = (en, vars) => (STR[en] || en).replace(/\{(\w+)\}/g, (_, k) => vars && k in vars ? vars[k] : '{' + k + '}');

// ---------- format catalog ----------
const Q = {
  high:   { crf: 20, vpx: 10, vpxB: '4M', mq: 3, wb: '4M', th: 8, ab: '192k', vq: 6 },
  medium: { crf: 24, vpx: 16, vpxB: '2M', mq: 5, wb: '2M', th: 6, ab: '128k', vq: 4 },
  small:  { crf: 29, vpx: 26, vpxB: '1M', mq: 9, wb: '1M', th: 4, ab: '96k',  vq: 2 },
};
const X264 = q => ['-c:v', 'libx264', '-preset', 'superfast', '-crf', String(q.crf), '-pix_fmt', 'yuv420p'];
const AAC = q => ['-c:a', 'aac', '-b:a', q.ab];
const MP4_V = ['h264', 'hevc', 'mpeg4', 'av1'];
const MP4_A = ['aac', 'mp3', 'ac3', 'eac3', 'alac', 'opus'];

const FORMATS = [
  // video
  { id: 'mp4', kind: 'video', label: 'Plays everywhere', mime: 'video/mp4', v: X264, a: AAC, extra: ['-movflags', '+faststart'], copyV: MP4_V, copyA: MP4_A },
  { id: 'mkv', kind: 'video', label: 'Matroska', mime: 'video/x-matroska', v: X264, a: AAC, copyV: '*', copyA: '*' },
  { id: 'mov', kind: 'video', label: 'Apple / iPhone', mime: 'video/quicktime', v: X264, a: AAC, extra: ['-movflags', '+faststart'], copyV: MP4_V, copyA: ['aac', 'mp3', 'alac', 'ac3', 'pcm_s16le'] },
  { id: 'webm', kind: 'video', label: 'Web / Chrome', mime: 'video/webm',
    v: q => ['-c:v', 'libvpx', '-deadline', 'realtime', '-cpu-used', '8', '-crf', String(q.vpx), '-b:v', q.vpxB, '-pix_fmt', 'yuv420p'],
    a: q => ['-c:a', 'libopus', '-b:a', q.ab], copyV: ['vp8', 'vp9', 'av1'], copyA: ['opus', 'vorbis'] },
  { id: 'avi', kind: 'video', label: 'Old players / TV', mime: 'video/x-msvideo',
    v: q => ['-c:v', 'mpeg4', '-q:v', String(q.mq), '-vtag', 'XVID', '-pix_fmt', 'yuv420p'],
    a: q => ['-c:a', 'libmp3lame', '-b:a', q.ab], copyV: ['mpeg4', 'mjpeg'], copyA: ['mp3', 'ac3', 'pcm_s16le'] },
  { id: 'm4v', kind: 'video', label: 'iTunes video', mime: 'video/x-m4v', v: X264, a: AAC, extra: ['-movflags', '+faststart'], copyV: MP4_V, copyA: ['aac', 'mp3', 'ac3', 'alac'] },
  { id: 'flv', kind: 'video', label: 'Flash video', mime: 'video/x-flv', v: X264, a: q => ['-c:a', 'aac', '-b:a', q.ab, '-ar', '44100'], copyV: ['h264'], copyA: ['aac', 'mp3'] },
  { id: 'wmv', kind: 'video', label: 'Windows Media', mime: 'video/x-ms-wmv',
    v: q => ['-c:v', 'wmv2', '-b:v', q.wb], a: q => ['-c:a', 'wmav2', '-b:a', q.ab], copyV: [], copyA: ['wmav2'] },
  { id: '3gp', kind: 'video', label: 'Basic phones', mime: 'video/3gpp',
    v: q => [...X264(q), '-profile:v', 'baseline'], a: q => ['-c:a', 'aac', '-b:a', '96k', '-ac', '2'], copyV: [], copyA: ['aac'], maxH: 480 },
  { id: 'mpg', kind: 'video', label: 'DVD / MPEG-2', mime: 'video/mpeg',
    v: q => ['-c:v', 'mpeg2video', '-q:v', String(q.mq), '-pix_fmt', 'yuv420p'], a: () => ['-c:a', 'mp2', '-b:a', '192k', '-ar', '48000'],
    extra: ['-f', 'mpeg'], copyV: ['mpeg2video', 'mpeg1video'], copyA: ['mp2'], mpegFps: true },
  { id: 'ts', kind: 'video', label: 'MPEG-TS stream', mime: 'video/mp2t', v: X264, a: AAC, extra: ['-f', 'mpegts'], copyV: ['h264', 'hevc', 'mpeg2video'], copyA: ['aac', 'mp3', 'ac3', 'mp2'] },
  { id: 'ogv', kind: 'video', label: 'Ogg Theora', mime: 'video/ogg',
    v: q => ['-c:v', 'libtheora', '-q:v', String(q.th)], a: q => ['-c:a', 'libvorbis', '-q:a', String(q.vq)], copyV: ['theora'], copyA: ['vorbis'] },
  // audio
  { id: 'mp3', kind: 'audio', label: 'Most common', mime: 'audio/mpeg', a: q => ['-c:a', 'libmp3lame', '-b:a', q.ab], copyA: ['mp3'] },
  { id: 'm4a', kind: 'audio', label: 'AAC / iPhone', mime: 'audio/mp4', a: AAC, copyA: ['aac', 'alac'] },
  { id: 'wav', kind: 'audio', label: 'Uncompressed', mime: 'audio/wav', a: () => ['-c:a', 'pcm_s16le'], copyA: ['pcm_s16le'] },
  { id: 'flac', kind: 'audio', label: 'Lossless', mime: 'audio/flac', a: () => ['-c:a', 'flac'], copyA: ['flac'] },
  { id: 'aac', kind: 'audio', label: 'Raw AAC', mime: 'audio/aac', a: AAC, copyA: ['aac'] },
  { id: 'ogg', kind: 'audio', label: 'Ogg Vorbis', mime: 'audio/ogg', a: q => ['-c:a', 'libvorbis', '-q:a', String(q.vq)], copyA: ['vorbis', 'opus'] },
  { id: 'opus', kind: 'audio', label: 'Small, clear', mime: 'audio/opus', a: q => ['-c:a', 'libopus', '-b:a', q.ab], copyA: ['opus'] },
  { id: 'wma', kind: 'audio', label: 'Windows Media', mime: 'audio/x-ms-wma', a: q => ['-c:a', 'wmav2', '-b:a', q.ab], copyA: ['wmav2'] },
  // gif
  { id: 'gif', kind: 'gif', label: 'Animated, no sound', mime: 'image/gif' },
  { id: 'webp', kind: 'gif', label: 'Animated WebP', mime: 'image/webp' },
];
const MPEG_FPS = [23.976, 24, 25, 29.97, 30, 50, 59.94, 60];

// ---------- state ----------
const $ = s => document.querySelector(s);
const state = { kind: 'video', fmt: 'mp4', quality: 'medium', running: false, cancel: false };
const jobs = [];
let jobSeq = 0;
let ffmpeg = null, wasmBlobURL = null, loadPromise = null;
let logSink = null;

// ---------- UI: formats & options ----------
function renderFormats() {
  const box = $('#formats');
  box.innerHTML = '';
  for (const f of FORMATS.filter(f => f.kind === state.kind)) {
    const b = document.createElement('button');
    b.className = 'fmt' + (f.id === state.fmt ? ' active' : '');
    b.innerHTML = `<b>${f.id.toUpperCase()}</b><small>${T(f.label)}</small>`;
    b.onclick = () => { state.fmt = f.id; renderFormats(); save(); };
    box.appendChild(b);
  }
  $('#resOpt').style.display = state.kind === 'audio' ? 'none' : '';
  $('#muteOpt').style.display = state.kind === 'video' ? '' : 'none';
  const res = $('#res');
  res.options[0].textContent = state.kind === 'gif' ? T('Auto (480 wide)') : T('Same as original');
  updateConvertBtn();
}
document.querySelectorAll('.tab').forEach(t => t.onclick = () => {
  document.querySelectorAll('.tab').forEach(x => x.classList.toggle('active', x === t));
  state.kind = t.dataset.kind;
  if (fmtOf(state.fmt).kind !== state.kind) state.fmt = FORMATS.find(f => f.kind === state.kind).id;
  renderFormats(); save();
});
document.querySelectorAll('#quality button').forEach(b => b.onclick = () => {
  document.querySelectorAll('#quality button').forEach(x => x.classList.toggle('active', x === b));
  state.quality = b.dataset.q; save();
});
const fmtOf = id => FORMATS.find(f => f.id === id);

function save() {
  try { localStorage.setItem('knc', JSON.stringify({ kind: state.kind, fmt: state.fmt, quality: state.quality, res: $('#res').value, fast: $('#fast').checked })); } catch {}
}
function restore() {
  try {
    const s = JSON.parse(localStorage.getItem('knc') || '{}');
    if (s.fmt && fmtOf(s.fmt)) { state.fmt = s.fmt; state.kind = fmtOf(s.fmt).kind; }
    if (s.quality && Q[s.quality]) state.quality = s.quality;
    if (s.res != null) $('#res').value = s.res;
    if (s.fast != null) $('#fast').checked = s.fast;
  } catch {}
  // a converter page (e.g. /mkv-to-mp4/) presets its own format and settings
  const d = document.body.dataset;
  if (d.presetFmt && fmtOf(d.presetFmt)) { state.fmt = d.presetFmt; state.kind = fmtOf(d.presetFmt).kind; }
  if (d.presetQuality && Q[d.presetQuality]) state.quality = d.presetQuality;
  if (d.presetRes != null) $('#res').value = d.presetRes;
  if (d.presetFast != null) $('#fast').checked = d.presetFast === '1';
  if (d.presetMute === '1') { $('#mute').checked = true; document.querySelector('details.adv').open = true; }
  if (d.presetTrim === '1') document.querySelector('details.adv').open = true;
  document.querySelectorAll('.tab').forEach(x => x.classList.toggle('active', x.dataset.kind === state.kind));
  document.querySelectorAll('#quality button').forEach(x => x.classList.toggle('active', x.dataset.q === state.quality));
}
$('#res').onchange = save; $('#fast').onchange = save;

// ---------- file input ----------
const drop = $('#drop'), input = $('#fileInput');
drop.onclick = () => input.click();
drop.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); input.click(); } };
input.onchange = () => { addFiles(input.files); input.value = ''; };
['dragenter', 'dragover'].forEach(ev => drop.addEventListener(ev, e => { e.preventDefault(); drop.classList.add('over'); }));
['dragleave', 'drop'].forEach(ev => drop.addEventListener(ev, e => { e.preventDefault(); drop.classList.remove('over'); }));
drop.addEventListener('drop', e => addFiles(e.dataTransfer.files));
document.addEventListener('dragover', e => e.preventDefault());
document.addEventListener('drop', e => { e.preventDefault(); if (e.target !== drop && !drop.contains(e.target)) addFiles(e.dataTransfer.files); });

// Opened with the app from the OS ("Open with" on desktop PWA)
if ('launchQueue' in window) {
  launchQueue.setConsumer(async p => {
    const files = [];
    for (const h of p.files || []) files.push(await h.getFile());
    addFiles(files);
  });
}

function addFiles(list) {
  for (const file of list) {
    if (!file || !file.size) continue;
    const job = { id: ++jobSeq, file, status: 'waiting', pct: 0, info: null, out: null };
    jobs.push(job);
    renderJob(job);
  }
  $('#queueWrap').hidden = jobs.length === 0;
  updateCount(); updateConvertBtn();
  if (jobs.length) loadEngine().catch(() => {});
}

// ---------- queue rendering ----------
const fmtSize = b => b < 1024 * 1024 ? (b / 1024).toFixed(0) + ' KB' : b < 1024 ** 3 ? (b / 1024 / 1024).toFixed(1) + ' MB' : (b / 1024 ** 3).toFixed(2) + ' GB';
const fmtTime = s => { s = Math.max(0, Math.round(s)); const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return (h ? h + ':' + String(m).padStart(2, '0') : m) + ':' + String(x).padStart(2, '0'); };
const extOf = n => (n.match(/\.([a-z0-9]+)$/i) || [, '?'])[1].toLowerCase();
const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

function renderJob(job) {
  let li = document.getElementById('job' + job.id);
  if (!li) {
    li = document.createElement('li');
    li.id = 'job' + job.id;
    $('#queue').appendChild(li);
  }
  li.className = 'job' + (job.status === 'done' ? ' done' : job.status === 'error' ? ' err' : '');
  const meta = [fmtSize(job.file.size)];
  if (job.info) {
    if (job.info.duration) meta.push(fmtTime(job.info.duration));
    if (job.info.height) meta.push(job.info.width + '×' + job.info.height);
    if (job.info.vcodec) meta.push(job.info.vcodec);
    else if (job.info.acodec) meta.push(job.info.acodec);
  }
  const st = {
    waiting: T('Waiting'), reading: T('Reading file…'), working: T('Converting… ') + Math.round(job.pct * 100) + '%',
    done: T('Done → ') + (job.out ? fmtSize(job.out.size) : ''), error: T('Failed: ') + (job.error || ''), canceled: T('Stopped'),
  }[job.status];
  const eta = job.status === 'working' && job.eta ? ` · about ${fmtTime(job.eta)} left` : '';
  const target = job.target ? ' → ' + job.target.toUpperCase() : '';
  let actions = '';
  if (job.status === 'done' && job.out) {
    actions = `<a class="btn primary small" href="${job.out.url}" download="${esc(job.out.name)}">${T('Download')}</a>`;
    if (canPreview(job.out)) actions += `<button class="btn ghost small" data-play="${job.id}">${job.preview ? T('Close') : T('Play')}</button>`;
    if (canShare(job.out)) actions += `<button class="btn ghost small" data-share="${job.id}">${T('Share')}</button>`;
  }
  let preview = '';
  if (job.preview && job.status === 'done' && job.out) {
    const k = previewKind(job.out);
    preview = '<div class="preview">' + (k === 'img' ? `<img src="${job.out.url}" alt="">`
      : k === 'audio' ? `<audio src="${job.out.url}" controls autoplay></audio>`
      : `<video src="${job.out.url}" controls autoplay playsinline></video>`) + '</div>';
  }
  li.innerHTML = `
    <div class="job-top">
      <div class="job-ico">${esc(extOf(job.file.name))}</div>
      <div class="job-main">
        <div class="job-name" title="${esc(job.file.name)}">${esc(job.file.name)}</div>
        <div class="job-meta">${meta.join(' · ')}${target}</div>
      </div>
      ${job.status === 'working' || job.status === 'reading' ? '' : `<button class="job-x" data-rm="${job.id}" aria-label="${T('Remove')}">×</button>`}
    </div>
    <div class="prog"><i style="width:${(job.status === 'done' || job.status === 'error' ? 1 : job.pct) * 100}%"></i></div>
    <div class="job-status"><span class="st">${esc(st)}${eta}</span><span class="job-actions">${actions}</span></div>${preview}`;
}
// play the result right on the page, without downloading it first
function previewKind(out) {
  const m = out.file.type || '';
  return m.startsWith('image/') ? 'img' : m.startsWith('audio/') ? 'audio' : 'video';
}
function canPreview(out) {
  const k = previewKind(out);
  if (k === 'img') return true;
  try { return document.createElement(k).canPlayType(out.file.type) !== ''; } catch { return false; }
}
$('#queue').addEventListener('click', e => {
  const rm = e.target.closest('[data-rm]');
  if (rm) {
    const i = jobs.findIndex(j => j.id === +rm.dataset.rm);
    if (i >= 0) { if (jobs[i].out) URL.revokeObjectURL(jobs[i].out.url); jobs.splice(i, 1); }
    document.getElementById('job' + rm.dataset.rm)?.remove();
    $('#queueWrap').hidden = jobs.length === 0; updateCount(); updateConvertBtn();
  }
  const pl = e.target.closest('[data-play]');
  if (pl) {
    const job = jobs.find(j => j.id === +pl.dataset.play);
    if (job) { job.preview = !job.preview; renderJob(job); }
  }
  const sh = e.target.closest('[data-share]');
  if (sh) {
    const job = jobs.find(j => j.id === +sh.dataset.share);
    navigator.share({ files: [job.out.file], title: job.out.name }).catch(() => {});
  }
});
$('#clearBtn').onclick = () => {
  for (const j of [...jobs]) if (['done', 'error', 'canceled'].includes(j.status)) {
    if (j.out) URL.revokeObjectURL(j.out.url);
    jobs.splice(jobs.indexOf(j), 1);
    document.getElementById('job' + j.id)?.remove();
  }
  $('#queueWrap').hidden = jobs.length === 0; updateCount(); updateConvertBtn();
};
function canShare(out) {
  try { return /Android|iPhone|iPad|Mobile/i.test(navigator.userAgent) && navigator.canShare && navigator.canShare({ files: [out.file] }); } catch { return false; }
}
function updateCount() { $('#count').textContent = jobs.length ? `(${jobs.length})` : ''; }
function updateConvertBtn() {
  const n = jobs.filter(j => j.status === 'waiting' || j.status === 'canceled' || j.status === 'error').length;
  const b = $('#convertBtn');
  b.disabled = state.running || n === 0;
  const up = state.fmt.toUpperCase();
  b.textContent = state.running ? T('Converting…') : n > 1 ? T('Convert {n} files to {f}', { n, f: up }) : T('Convert to {f}', { f: up });
  $('#cancelBtn').hidden = !state.running;
}

// ---------- engine ----------
function setEngine(text, cls = '') { const e = $('#engine'); e.textContent = text; e.className = 'pill ' + cls; }

async function fetchWasm() {
  if (wasmBlobURL) return wasmBlobURL;
  const r = await fetch(CORE_WASM);
  if (!r.ok) throw new Error(T('Could not download engine (') + r.status + ')');
  const total = +r.headers.get('content-length') || WASM_SIZE;
  const reader = r.body.getReader();
  const parts = []; let got = 0;
  for (;;) {
    const { done, value } = await reader.read();
    if (done) break;
    parts.push(value); got += value.length;
    setEngine(T('Engine: loading ') + Math.min(99, Math.round(got / total * 100)) + '%', 'busy');
  }
  wasmBlobURL = URL.createObjectURL(new Blob(parts, { type: 'application/wasm' }));
  return wasmBlobURL;
}

function loadEngine() {
  if (loadPromise) return loadPromise;
  loadPromise = (async () => {
    setEngine(T('Engine: loading…'), 'busy');
    const wasmURL = await fetchWasm();
    ffmpeg = new FFmpeg();
    ffmpeg.on('log', ({ message }) => { if (logSink) logSink(message); });
    await ffmpeg.load({ coreURL: CORE_JS, wasmURL });
    setEngine(T('Engine: ready'), 'ready');
    return ffmpeg;
  })().catch(err => {
    loadPromise = null;
    setEngine(T('Engine: failed'), '');
    console.error(err);
    alert(T('The converter engine could not load. Check your internet connection and reload the page.') + '\n\n' + (err.message || err));
    throw err;
  });
  return loadPromise;
}

async function resetEngine() {
  try { ffmpeg?.terminate(); } catch {}
  ffmpeg = null; loadPromise = null;
  await loadEngine();
}

// run ffmpeg while collecting its log
async function run(args, onLine) {
  const lines = [];
  logSink = m => { lines.push(m); onLine && onLine(m); };
  let code;
  try { code = await ffmpeg.exec(args); } finally { logSink = null; }
  return { code, log: lines.join('\n') };
}

function parseInfo(log) {
  const info = {};
  const d = log.match(/Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)/);
  if (d) info.duration = +d[1] * 3600 + +d[2] * 60 + +d[3];
  const v = log.match(/Stream #\d+:\d+[^\n]*?: Video: ([a-z0-9_]+)[^\n]*/i);
  if (v && !/attached pic/.test(v[0])) {
    info.vcodec = v[1].toLowerCase();
    const wh = v[0].match(/, (\d{2,5})x(\d{2,5})/);
    if (wh) { info.width = +wh[1]; info.height = +wh[2]; }
    const fps = v[0].match(/, ([\d.]+) (?:fps|tbr)/);
    if (fps) info.fps = +fps[1];
  }
  const a = log.match(/Stream #\d+:\d+[^\n]*?: Audio: ([a-z0-9_]+)/i);
  if (a) info.acodec = a[1].toLowerCase();
  return info;
}

function parseTime(s) {
  s = (s || '').trim();
  if (!s) return null;
  const parts = s.split(':').map(Number);
  if (parts.some(isNaN)) return NaN;
  return parts.reduce((acc, n) => acc * 60 + n, 0);
}

// ---------- build ffmpeg args ----------
function buildArgs(job, input, output, o) {
  const f = o.fmt, q = Q[o.quality], info = job.info;
  const args = ['-hide_banner'];
  if (o.start) args.push('-ss', String(o.start));
  args.push('-i', input);
  if (o.end) args.push('-t', String(o.end - (o.start || 0)));
  const copyOK = (list, codec) => codec && (list === '*' || (list || []).includes(codec));
  let filters = [];

  if (f.kind === 'audio') {
    if (!info.acodec) throw new Error(T('This file has no sound to extract'));
    args.push('-map', '0:a:0', '-vn', '-sn', '-dn');
    args.push(...(o.fast && copyOK(f.copyA, info.acodec) ? ['-c:a', 'copy'] : f.a(q)));
  } else if (f.kind === 'gif') {
    if (!info.vcodec) throw new Error(T('This file has no video'));
    const w = o.res ? `-2:${o.res}` : `'min(480,iw)':-2`;
    const fps = f.id === 'gif' ? 12 : 15;
    if (f.id === 'gif') {
      args.push('-filter_complex', `[0:v:0]fps=${fps},scale=${w}:flags=lanczos,split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4`, '-loop', '0');
    } else {
      args.push('-map', '0:v:0', '-vf', `fps=${fps},scale=${w}:flags=lanczos`, '-c:v', 'libwebp', '-quality', String({ high: 85, medium: 70, small: 50 }[o.quality]), '-loop', '0');
    }
    args.push('-an');
  } else {
    if (!info.vcodec) throw new Error(T('This file has no video. Choose an audio format instead.'));
    let h = o.res;
    if (f.maxH && (!h || h > f.maxH) && info.height > f.maxH) h = f.maxH;
    const scaling = h && info.height && h < info.height;
    const vcopy = o.fast && !scaling && copyOK(f.copyV, info.vcodec);
    args.push('-map', '0:v:0');
    if (o.mute) args.push('-an'); else args.push('-map', '0:a:0?');
    args.push('-sn', '-dn');
    if (vcopy) {
      args.push('-c:v', 'copy');
      if (info.vcodec === 'hevc' && ['mp4', 'mov', 'm4v'].includes(f.id)) args.push('-tag:v', 'hvc1');
    } else {
      args.push(...f.v(q));
      // even dimensions are required by most encoders
      filters.push(scaling ? `scale=-2:${h}` : 'scale=trunc(iw/2)*2:trunc(ih/2)*2');
      if (f.mpegFps && !MPEG_FPS.some(r => Math.abs(r - (info.fps || 0)) < 0.01)) args.push('-r', '30');
      if (filters.length) args.push('-vf', filters.join(','));
    }
    if (!o.mute && info.acodec) {
      args.push(...(o.fast && copyOK(f.copyA, info.acodec) ? ['-c:a', 'copy'] : f.a(q)));
    }
    if (f.extra) args.push(...f.extra);
    job.copied = vcopy;
  }
  if (f.kind !== 'video' && f.extra) args.push(...f.extra);
  args.push(output);
  return args;
}

// ---------- anonymous usage count ----------
// Sends only "from format, to format, page language". No file name, size, cookie or ID.
function countConversion(src, dst) {
  if (location.hostname !== 'converter.knoortools.com') return;
  try {
    const s = String(src || '').toLowerCase();
    navigator.sendBeacon('/api/c', new Blob([JSON.stringify({
      s: /^[a-z0-9]{1,6}$/.test(s) ? s : 'other', d: dst, l: (document.documentElement.lang || 'en').slice(0, 2),
    })], { type: 'application/json' }));
  } catch {}
}

// ---------- convert ----------
async function convertJob(job, o) {
  const f = o.fmt;
  job.status = 'reading'; job.pct = 0; job.eta = 0; job.error = ''; job.target = f.id;
  if (job.out) { URL.revokeObjectURL(job.out.url); job.out = null; }
  renderJob(job);
  await loadEngine();

  const dir = '/in' + job.id;
  const ext = extOf(job.file.name);
  // WORKERFS reads the file in place, so big files are not copied into memory
  let input, mounted = false;
  const fileName = 'input.' + (ext === '?' ? 'bin' : ext);
  const file = new File([job.file], fileName, { type: job.file.type });
  try {
    await ffmpeg.createDir(dir);
    await ffmpeg.mount('WORKERFS', { files: [file] }, dir);
    mounted = true;
    input = `${dir}/${fileName}`;
  } catch {
    input = '/' + fileName.replace('input', 'input' + job.id);
    await ffmpeg.writeFile(input, new Uint8Array(await job.file.arrayBuffer()));
  }
  const output = `/out${job.id}.${f.id}`;

  try {
    const probe = await run(['-hide_banner', '-i', input]);
    job.info = parseInfo(probe.log);
    if (!job.info.vcodec && !job.info.acodec) throw new Error(T('Not a video or audio file, or the format is not supported'));
    renderJob(job);

    const start = o.start || 0;
    let span = (o.end || job.info.duration || 0) - start;
    if (span <= 0) span = job.info.duration || 0;
    const args = buildArgs(job, input, output, o);
    console.log('ffmpeg', args.join(' '));

    job.status = 'working'; renderJob(job);
    const t0 = performance.now();
    let lastErr = '';
    let lastPaint = 0;
    const res = await run(args, line => {
      const m = line.match(/time=\s*(\d+):(\d+):(\d+(?:\.\d+)?)/);
      if (m && span) {
        const t = +m[1] * 3600 + +m[2] * 60 + +m[3];
        job.pct = Math.min(0.99, t / span);
        const el = (performance.now() - t0) / 1000;
        job.eta = job.pct > 0.03 ? el / job.pct - el : 0;
        if (performance.now() - lastPaint > 250) { lastPaint = performance.now(); renderJob(job); }
      }
      if (/error|invalid|not supported|could not|unable/i.test(line) && !/^\s*Stream/.test(line)) lastErr = line.trim();
    });
    if (state.cancel) throw new Error('canceled');
    if (res.code !== 0) throw new Error(lastErr || T('Conversion failed (code ') + res.code + ')');

    const data = await ffmpeg.readFile(output);
    if (!data || !data.length) throw new Error(T('Output is empty'));
    const base = job.file.name.replace(/\.[^.]+$/, '') || 'video';
    const name = base + (ext === f.id ? '-converted' : '') + '.' + f.id;
    const outFile = new File([data], name, { type: f.mime });
    job.out = { name, size: outFile.size, file: outFile, url: URL.createObjectURL(outFile) };
    job.status = 'done'; job.pct = 1;
    countConversion(ext, f.id);
  } finally {
    try { await ffmpeg.deleteFile(output); } catch {}
    if (mounted) { try { await ffmpeg.unmount(dir); await ffmpeg.deleteDir(dir); } catch {} }
    else { try { await ffmpeg.deleteFile(input); } catch {} }
  }
  renderJob(job);
}

$('#convertBtn').onclick = async () => {
  const start = parseTime($('#tStart').value), end = parseTime($('#tEnd').value);
  if (Number.isNaN(start) || Number.isNaN(end)) return alert(T('Start and end must look like 1:30 or 90'));
  if (start != null && end != null && end <= start) return alert(T('End must be after start'));
  const o = { fmt: fmtOf(state.fmt), quality: state.quality, res: +$('#res').value || 0, mute: $('#mute').checked, fast: $('#fast').checked, start: start || 0, end: end || 0 };

  state.running = true; state.cancel = false; updateConvertBtn();
  try { await loadEngine(); } catch { state.running = false; updateConvertBtn(); return; }
  for (const job of jobs) {
    if (state.cancel) break;
    if (!['waiting', 'canceled', 'error'].includes(job.status)) continue;
    try {
      await convertJob(job, o);
    } catch (err) {
      if (state.cancel) { job.status = 'canceled'; }
      else {
        job.status = 'error';
        job.error = String(err.message || err).replace(/^Error:\s*/, '').slice(0, 160);
        console.error(err);
      }
      renderJob(job);
      // the engine may be in a bad state after a crash or stop
      if (state.cancel || /memory|abort|RuntimeError/i.test(String(err))) await resetEngine().catch(() => {});
    }
  }
  state.running = false; state.cancel = false; updateConvertBtn();
  const done = jobs.filter(j => j.status === 'done').length;
  document.title = done ? `(${done} done) K.Noor Converter` : 'K.Noor Converter';
  if (done) showShareTool();
};

// ---------- "share this tool" card, shown after a successful conversion ----------
function pageUrl() {
  return document.querySelector('link[rel=canonical]')?.href || location.href;
}
function showShareTool() {
  const box = $('#shareTool');
  if (!box || !box.hidden) return;
  const text = (box.dataset.msg || 'Free video converter that works right in your browser:') + ' ' + pageUrl();
  $('#shareWa').href = 'https://wa.me/?text=' + encodeURIComponent(text);
  box.hidden = false;
}
$('#shareCopy')?.addEventListener('click', async () => {
  const url = pageUrl();
  try {
    if (navigator.share && /Android|iPhone|iPad|Mobile/i.test(navigator.userAgent)) { await navigator.share({ url }); return; }
    await navigator.clipboard.writeText(url);
    $('#shareCopy').textContent = T('Link copied');
  } catch {}
});

$('#cancelBtn').onclick = async () => {
  state.cancel = true;
  // terminating the worker is the only way to stop a running ffmpeg
  try { ffmpeg?.terminate(); } catch {}
};

// ---------- install / PWA ----------
let installEvt = null;
window.addEventListener('beforeinstallprompt', e => { e.preventDefault(); installEvt = e; $('#installBtn').hidden = false; });
$('#installBtn').onclick = async () => { if (!installEvt) return; installEvt.prompt(); await installEvt.userChoice; installEvt = null; $('#installBtn').hidden = true; };
window.addEventListener('appinstalled', () => { $('#installBtn').hidden = true; });
const isIOS = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
if (isIOS && !navigator.standalone) $('#iosTip').hidden = false;
if ('serviceWorker' in navigator && location.protocol !== 'file:') navigator.serviceWorker.register(new URL('sw.js', import.meta.url)).catch(() => {});

restore();
renderFormats();
