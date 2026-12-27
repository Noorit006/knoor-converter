"""Builds the K.Noor Converter site: home page, one page per conversion, legal pages, sitemap.

Run:  py src/build.py        (from the converter folder, or anywhere)
Edit BASE_URL after buying the domain and ADSENSE_CLIENT after AdSense approval, then run again.
"""
import html, json, datetime, pathlib, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import importlib
# languages, in the order they appear in the language menu (English first; page content for English is below)
LANG_ORDER = ["en", "es", "pt", "fr", "de", "it", "id", "tr", "vi", "ru", "ja", "ar", "ur", "hi"]
LANG_ORDER = [c for c in LANG_ORDER if (pathlib.Path(__file__).resolve().parent / "lang" / f"{c}.py").exists()]
from notes import NOTES, NOTES_L
L = {c: importlib.import_module("lang." + c) for c in LANG_ORDER}
UI = {c: L[c].UI for c in LANG_ORDER}

def prefix(lang):
    return "" if lang == "en" else lang + "/"

def alts_for(path, langs=None):
    """Same page in every language: '' -> {'en': '', 'ar': 'ar', ...}; 'cut-video' -> {'en': 'cut-video', 'ar': 'ar/cut-video'}.
    langs limits it to the languages that have the page (English-only pages pass ['en'])."""
    return {c: (prefix(c) + path).rstrip("/") for c in (langs or LANG_ORDER)}

def langs_of(slug):
    """Languages that have a translation of a conversion page (English always)."""
    return [c for c in LANG_ORDER if c == "en" or slug in L[c].PAGES]

# ---------------- settings ----------------
BASE_URL = "https://converter.knoortools.com/"   # final address of the site, ending in /
ADSENSE_CLIENT = "ca-pub-3460159052728066"                               # e.g. "ca-pub-1234567890123456"; empty = no ads
ADSENSE_SLOTS = {"top": "", "content": ""}        # ad unit slot ids from AdSense (optional)
WHATSAPP = "https://wa.me/966510361730?text=Hello%20K.Noor%20Converter"
MAIN_SITE = "https://knoortools.com/"
UPDATED = "8 December 2026"

SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
YEAR = datetime.date.today().year
TEMPLATE = (SRC / "template.html").read_text(encoding="utf-8")
APP_BLOCK = (SRC / "app-block.html").read_text(encoding="utf-8")

# ---------------- format facts (used to write each page) ----------------
F = {
    "mp4": ("MP4", "MP4 (MPEG-4 Part 14) is the most widely supported video format. It plays on every phone, computer, smart TV and website, and keeps good quality at a small size, usually with H.264 video and AAC sound."),
    "mkv": ("MKV", "MKV (Matroska) is a flexible container often used for films and series. It can hold many audio tracks and subtitles, but iPhones, some TVs and many editing apps cannot open it."),
    "mov": ("MOV", "MOV is Apple's QuickTime format. iPhones and Macs record in it, but Windows PCs, Android phones and many websites handle it poorly."),
    "avi": ("AVI", "AVI is an older Microsoft format from the 1990s. Old DVD players, car screens and TVs still like it, but its files are large and modern phones often cannot play them."),
    "webm": ("WebM", "WebM is an open format made for the web by Google. Chrome and Android play it well, but iPhones, Windows apps and editors often do not."),
    "wmv": ("WMV", "WMV (Windows Media Video) is an old Microsoft format. It plays in Windows Media Player but is badly supported on phones, Macs and modern websites."),
    "flv": ("FLV", "FLV is the old Flash Video format used by websites before 2015. Flash is gone, so most devices no longer play FLV files."),
    "3gp": ("3GP", "3GP is the video format of older basic mobile phones. The files are tiny but low quality, and many new devices refuse them."),
    "mpg": ("MPG", "MPG (MPEG-1 and MPEG-2) is the format of DVDs and old camcorders. The files are big compared with modern formats."),
    "ts": ("TS", "TS (MPEG transport stream) comes from TV recorders, set-top boxes and live streams. It is built for broadcasting, not for sharing or editing."),
    "mp3": ("MP3", "MP3 is the most popular audio format in the world. Every phone, car stereo, speaker and music app plays it."),
    "wav": ("WAV", "WAV is uncompressed audio with perfect quality, used for editing and recording. The files are about ten times bigger than MP3."),
    "m4a": ("M4A", "M4A is AAC audio in an MP4 container, used by iPhones, iTunes and voice recorders. Some cars, old players and Windows tools cannot play it."),
    "flac": ("FLAC", "FLAC is lossless audio: the same quality as a CD at about half the size. Many phones, cars and simple players do not support it."),
    "gif": ("GIF", "GIF is the classic animated image. It plays everywhere without a player, on websites, chats and emails, but it has no sound."),
    "webp": ("WebP", "Animated WebP is a modern replacement for GIF: smaller files and better colours, supported by all current browsers."),
    "ogg": ("OGG", "OGG is an open audio format, usually with Vorbis or Opus sound. Games, Android apps and Linux use it, but many cars, iPhones and simple players cannot play it."),
    "opus": ("OPUS", "Opus is a modern audio codec that sounds clear at very small sizes. WhatsApp, Telegram and Discord use it for voice notes, but many players and cars do not support it."),
    "hevc": ("HEVC", "HEVC (H.265) is a newer video codec that makes files about half the size of H.264. iPhones and many cameras record in it, but older PCs, TVs and editors often cannot play it."),
}

# slug, from, to, target format, h1, title, description, lead, page-specific FAQs, preset extras
PAGES = [
    ("mp4-to-mp3", "mp4", "mp3", "mp3", "MP4 to MP3 Converter",
     "MP4 to MP3 Converter - Free, Fast, No Upload",
     "Convert MP4 to MP3 online for free. Extract the sound from any video in seconds, on your phone or computer. Your files are never uploaded.",
     "Take the audio out of an MP4 video and save it as an MP3 you can play anywhere. It works on phone and computer, and the file never leaves your device.",
     [("Will the MP3 sound as good as the video?", "Yes. Choose High quality for 192 kbps, which sounds the same as the original for most people. Medium (128 kbps) is fine for speech and keeps the file small."),
      ("Can I cut only part of the video?", "Yes. Open More options and set a start and end time, for example 1:20 to 3:45. Only that part is turned into MP3.")]),
    ("video-to-mp3", "video", "mp3", "mp3", "Video to MP3 Converter",
     "Video to MP3 Converter - Extract Audio from Any Video",
     "Extract audio from MP4, MKV, MOV, AVI, WebM and more as MP3. Free, private, works in your browser on phone and PC.",
     "Get the sound from any video file as an MP3: songs, lectures, speeches or voice notes. Any video format works, and nothing is uploaded.",
     [("Which video formats can I use?", "MP4, MKV, MOV, AVI, WebM, FLV, WMV, 3GP, MPG, TS and most other video files. If your device can save it, the converter can usually read it."),
      ("Can I convert many videos at once?", "Yes. Select or drop several files and press Convert. They are converted one after another and each gets its own Download button.")]),
    ("mkv-to-mp4", "mkv", "mp4", "mp4", "MKV to MP4 Converter",
     "MKV to MP4 Converter - Free and Fast, No Upload",
     "Convert MKV to MP4 for free so it plays on iPhone, TV and any device. Often takes seconds with no quality loss. Private, no upload.",
     "Turn MKV films and episodes into MP4 that plays on iPhone, Android, smart TVs and editors. Most MKV files convert in seconds with no quality loss.",
     [("Why is MKV to MP4 so fast?", "Most MKV files already contain H.264 or H.265 video. With Fast mode on, the converter moves the video into an MP4 container without re-encoding it, so the quality stays exactly the same."),
      ("Are subtitles kept?", "The converter keeps the main video and the first audio track. Built-in subtitles are not copied, because MP4 players handle them poorly.")]),
    ("mov-to-mp4", "mov", "mp4", "mp4", "MOV to MP4 Converter",
     "MOV to MP4 Converter - Convert iPhone Videos Free",
     "Convert MOV to MP4 free. Make iPhone and Mac videos play on Windows, Android and websites. No upload, no sign-up.",
     "Change iPhone and Mac MOV videos into MP4 so they play on Windows, Android, WhatsApp and every website. Free, and your videos stay on your device.",
     [("Will my iPhone video lose quality?", "Usually not. iPhone MOV files use H.264 or HEVC video, which Fast mode copies straight into MP4 without changing a single frame."),
      ("Can I make the file smaller at the same time?", "Yes. Pick 1080p or 720p and the Small file quality. A 4K iPhone clip can shrink to a fraction of its size.")]),
    ("avi-to-mp4", "avi", "mp4", "mp4", "AVI to MP4 Converter",
     "AVI to MP4 Converter - Free, Fast, Private",
     "Convert AVI to MP4 online for free. Smaller files that play on phones, TVs and websites. Works offline, nothing is uploaded.",
     "Bring old AVI videos up to date. MP4 files are smaller and play on any phone, tablet, TV or website.",
     [("Will the MP4 be smaller than the AVI?", "Usually yes, often half the size or less, because MP4 uses the more efficient H.264 codec."),
      ("My AVI is very old. Will it work?", "Most AVI files with DivX, Xvid, MJPEG or MPEG-4 video convert fine. If one fails, the error message says why.")]),
    ("webm-to-mp4", "webm", "mp4", "mp4", "WebM to MP4 Converter",
     "WebM to MP4 Converter - Free, No Upload",
     "Convert WebM to MP4 for free so it plays on iPhone, Windows and video editors. Private conversion in your browser.",
     "Turn WebM videos from Chrome, screen recorders and websites into MP4 that works on iPhone, Windows and every editing app.",
     [("Why won't my WebM play on iPhone?", "Older iPhones do not support the VP8 and VP9 codecs used in WebM. Converting to MP4 with H.264 fixes that."),
      ("Does it work for screen recordings?", "Yes. Screen recordings saved as WebM convert well. Choose Same as original to keep text sharp.")]),
    ("wmv-to-mp4", "wmv", "mp4", "mp4", "WMV to MP4 Converter",
     "WMV to MP4 Converter - Free Online, No Upload",
     "Convert WMV to MP4 for free. Make old Windows Media videos play on phones, Macs and TVs. Nothing is uploaded.",
     "Rescue old Windows Media videos. Convert WMV to MP4 so they play on Mac, iPhone, Android and smart TVs.",
     [("Will my Mac play the MP4?", "Yes. MP4 with H.264 plays in QuickTime, Photos and every Mac app, unlike WMV."),
      ("Is the quality kept?", "Choose High quality to keep the picture as close to the original as possible. WMV is re-encoded, so the converter cannot improve quality that was not there.")]),
    ("flv-to-mp4", "flv", "mp4", "mp4", "FLV to MP4 Converter",
     "FLV to MP4 Converter - Free and Private",
     "Convert old FLV Flash videos to MP4 for free. Plays on every device. Fast, private, no upload.",
     "Flash is dead, but your FLV videos don't have to be. Convert them to MP4 and play them on any device again.",
     [("Why is FLV to MP4 sometimes instant?", "Many FLV files contain H.264 video and AAC sound already. Fast mode copies them into MP4 without re-encoding."),
      ("Do I need Flash Player?", "No. The converter reads FLV files directly. No plug-in is needed.")]),
    ("3gp-to-mp4", "3gp", "mp4", "mp4", "3GP to MP4 Converter",
     "3GP to MP4 Converter - Free, Works on Phone",
     "Convert 3GP videos from old phones to MP4 for free. Plays on new phones, PCs and TVs. Nothing uploaded.",
     "Old phone videos saved as 3GP? Convert them to MP4 and keep those memories playable on today's phones and computers.",
     [("Will the video look better in MP4?", "Converting cannot add detail the old phone did not record, but the MP4 will play everywhere and the colours and sound are kept."),
      ("Can I do it on my phone?", "Yes. Open this page on your phone, tap to choose the 3GP file and press Convert.")]),
    ("mpg-to-mp4", "mpg", "mp4", "mp4", "MPG to MP4 Converter",
     "MPG to MP4 Converter - Convert DVD and MPEG Video Free",
     "Convert MPG and MPEG videos to MP4 for free. Much smaller files, same picture. Private, no upload.",
     "Convert MPG and MPEG videos from DVDs and old camcorders to MP4. The file usually becomes much smaller with the same picture.",
     [("Can I convert VOB files from a DVD?", "Yes. VOB files are MPEG-2 video, so you can choose them and convert them like any MPG."),
      ("How much smaller will it be?", "Often three to five times smaller, because H.264 compresses far better than MPEG-2.")]),
    ("ts-to-mp4", "ts", "mp4", "mp4", "TS to MP4 Converter",
     "TS to MP4 Converter - Free, Fast, No Upload",
     "Convert TS video from TV recorders and streams to MP4 for free. Often instant with no quality loss.",
     "Convert TS recordings from TV boxes, receivers and streams into MP4 you can watch, edit and share anywhere.",
     [("Why is it so quick?", "Most TS files contain H.264 video and AAC audio. Fast mode copies them into MP4 without re-encoding, so even long recordings finish fast."),
      ("Can I cut out adverts?", "You can keep one part of the recording with the start and end times in More options.")]),
    ("mp4-to-webm", "mp4", "webm", "webm", "MP4 to WebM Converter",
     "MP4 to WebM Converter - Free, Private",
     "Convert MP4 to WebM for websites and web apps. Free, open format, converted on your own device.",
     "Make WebM videos for your website or web app. WebM is open and royalty-free, and Chrome, Firefox and Android play it natively.",
     [("Which codec is used?", "VP8 video with Opus audio, the most compatible WebM combination."),
      ("Is WebM smaller than MP4?", "At the same quality the sizes are similar. Use Small file quality for the lightest files on web pages.")]),
    ("mp4-to-avi", "mp4", "avi", "avi", "MP4 to AVI Converter",
     "MP4 to AVI Converter - For Old TVs and Players",
     "Convert MP4 to AVI (Xvid) for older TVs, DVD players and car screens. Free, no upload.",
     "Need a video for an older TV, DVD player or car screen? Convert MP4 to AVI with Xvid video and MP3 sound, which old players understand.",
     [("Which AVI type do you make?", "MPEG-4 Part 2 video tagged as Xvid with MP3 sound, the most widely supported AVI for USB players."),
      ("My player wants smaller videos.", "Choose 480p in Resolution. Many older players cannot handle HD.")]),
    ("mp4-to-mov", "mp4", "mov", "mov", "MP4 to MOV Converter",
     "MP4 to MOV Converter - Free, for Mac and iMovie",
     "Convert MP4 to MOV for Mac, iMovie and Final Cut. Usually instant with no quality loss. Free and private.",
     "Make MOV files for Mac apps, iMovie and Final Cut. Most MP4 files are re-wrapped as MOV in seconds without quality loss.",
     [("Is anything re-encoded?", "With Fast mode on, H.264 and HEVC video is copied as it is. Only the container changes."),
      ("Will the file size change?", "Hardly at all when Fast mode copies the streams.")]),
    ("mp4-to-mkv", "mp4", "mkv", "mkv", "MP4 to MKV Converter",
     "MP4 to MKV Converter - Free, Instant, No Upload",
     "Convert MP4 to MKV for free in seconds without quality loss. Private, works in your browser.",
     "Wrap MP4 videos into MKV for media servers like Plex and Kodi. The streams are copied, so it takes seconds with no quality loss.",
     [("Does the quality change?", "No. MKV can hold almost any codec, so Fast mode copies the video and audio exactly."),
      ("Why use MKV?", "MKV is popular with media servers and players like VLC, Plex and Kodi, and is good for archiving.")]),
    ("mp4-to-gif", "mp4", "gif", "gif", "MP4 to GIF Converter",
     "MP4 to GIF Converter - Make GIFs from Video Free",
     "Convert MP4 to GIF online for free. Pick start and end time, choose size, and get a smooth animated GIF. No upload, no watermark.",
     "Make an animated GIF from any MP4 clip. Set a start and end time, choose the size, and share the GIF in chats, emails and websites. No watermark.",
     [("How do I keep the GIF small?", "Keep the clip short (3 to 6 seconds is ideal) and choose 360p or 240p. GIFs grow very fast with length and size."),
      ("Is there a watermark?", "No. The GIF is yours, with no watermark or logo.")]),
    ("video-to-gif", "video", "gif", "gif", "Video to GIF Maker",
     "Video to GIF Maker - Free, No Watermark",
     "Turn any video into an animated GIF. Free, no watermark, no sign-up, and your video never leaves your device.",
     "Turn any video into an animated GIF in a few taps. Works with MP4, MOV, WebM, MKV and more, with no watermark.",
     [("Can I make an animated WebP instead?", "Yes. In the GIF tab choose WebP. It is smaller than GIF and has better colours."),
      ("Which part of the video becomes the GIF?", "The whole video, unless you set a start and end time in More options. Short clips make the best GIFs.")]),
    ("mov-to-gif", "mov", "gif", "gif", "MOV to GIF Converter",
     "MOV to GIF Converter - iPhone Video to GIF Free",
     "Convert MOV and iPhone videos to animated GIFs for free. No watermark, no upload.",
     "Turn iPhone and Mac MOV clips into animated GIFs for chats and social media. Free, with no watermark.",
     [("Can I make a GIF from a Live Photo?", "Yes. Export the Live Photo as a video first (in Photos, share and save as video), then convert the MOV here."),
      ("What size should I pick?", "Auto gives 480 pixels wide, good for chats. Pick 360p or 240p for smaller files.")]),
    ("mp4-to-wav", "mp4", "wav", "wav", "MP4 to WAV Converter",
     "MP4 to WAV Converter - Extract Lossless Audio Free",
     "Convert MP4 to WAV for editing and recording. Uncompressed audio, free, private, no upload.",
     "Extract the sound of a video as an uncompressed WAV file, ready for editing in Audacity, Premiere, FL Studio or any audio app.",
     [("Is WAV better quality than MP3?", "WAV is uncompressed, so nothing more is lost. It cannot be better than the audio inside the video, but it is the best choice for editing."),
      ("Why is the WAV file so big?", "Uncompressed audio takes about 10 MB per minute. Use MP3 if you only want to listen.")]),
    ("m4a-to-mp3", "m4a", "mp3", "mp3", "M4A to MP3 Converter",
     "M4A to MP3 Converter - Free, Fast, Private",
     "Convert M4A to MP3 for free. Make iPhone recordings and iTunes audio play in any car, speaker or app. No upload.",
     "Change iPhone voice memos and iTunes M4A files into MP3 that plays in every car, speaker and music app.",
     [("Can I convert iPhone voice memos?", "Yes. Voice memos are M4A files. Share them to Files, then choose them here."),
      ("Which quality should I pick?", "Medium (128 kbps) is great for voice. Use High (192 kbps) for music.")]),
    ("wav-to-mp3", "wav", "mp3", "mp3", "WAV to MP3 Converter",
     "WAV to MP3 Converter - Free, Shrink Audio Files",
     "Convert WAV to MP3 for free. Make audio files about ten times smaller with great sound. Private, no upload.",
     "Shrink big WAV recordings into MP3, about ten times smaller, while keeping the sound clear.",
     [("How much smaller will it be?", "A 50 MB WAV usually becomes about 5 MB as a 128 kbps MP3."),
      ("Can I convert a whole album?", "Yes. Select all the WAV files at once and press Convert.")]),
    ("flac-to-mp3", "flac", "mp3", "mp3", "FLAC to MP3 Converter",
     "FLAC to MP3 Converter - Free, Private",
     "Convert FLAC to MP3 for free so your music plays on any phone, car or player. Batch conversion, no upload.",
     "Turn lossless FLAC music into MP3 for phones, cars and players that don't support FLAC. Convert a whole album at once.",
     [("Will I hear a difference?", "At High quality (192 kbps) most people cannot hear a difference on phones, cars or earbuds."),
      ("Are song tags kept?", "Title and artist tags are usually carried over to the MP3.")]),
    ("mkv-to-mp3", "mkv", "mp3", "mp3", "MKV to MP3 Converter",
     "MKV to MP3 Converter - Extract Audio from MKV Free",
     "Extract the audio from MKV videos as MP3 for free. Private, no upload, works on phone and PC.",
     "Get the soundtrack or dialogue from an MKV film or episode as an MP3 file.",
     [("Which audio track is used?", "The first audio track of the MKV, which is normally the main language."),
      ("Can I take only a song from the film?", "Yes. Set the start and end time in More options.")]),
    ("webm-to-mp3", "webm", "mp3", "mp3", "WebM to MP3 Converter",
     "WebM to MP3 Converter - Free, No Upload",
     "Convert WebM to MP3 for free. Extract audio from WebM videos and recordings. Private, in your browser.",
     "Extract the sound from WebM videos and browser recordings as an MP3 that plays everywhere.",
     [("Can I convert WebM audio-only files?", "Yes. WebM files with only Opus or Vorbis sound convert to MP3 the same way."),
      ("Can I use it on Android?", "Yes. Open this page in Chrome, choose the file and press Convert.")]),
    ("video-compressor", "video", "mp4", "mp4", "Video Compressor",
     "Video Compressor - Reduce Video Size Free, No Upload",
     "Compress videos online for free. Make big videos small enough for WhatsApp, email and upload. Private, nothing leaves your device.",
     "Make large videos small enough for WhatsApp, email or uploading. Lower the resolution and quality and get an MP4 that is a fraction of the size.",
     [("How small will my video get?", "With 720p and Small file quality, a phone video often shrinks to 10 to 30 percent of its size. Try 480p for even smaller files."),
      ("Will it fit WhatsApp's limit?", "For long videos choose 480p and Small file. You can also cut the video to the part you need with the start and end times.")],
     {"quality": "small", "res": "720", "fast": "0", "how": "How to compress a video"}),
    ("audio-converter", "audio", "mp3", "mp3", "Audio Converter",
     "Audio Converter - MP3, WAV, M4A, FLAC, OGG Free",
     "Free audio converter: convert between MP3, WAV, M4A, AAC, FLAC, OGG, OPUS and WMA. Batch conversion, no upload.",
     "Convert any audio file to MP3, WAV, M4A, FLAC, OGG, OPUS, AAC or WMA. Pick the format in the Audio tab and convert many files at once.",
     [("Which formats can I convert to?", "MP3, M4A, WAV, FLAC, AAC, OGG, OPUS and WMA."),
      ("Can I extract audio from a video?", "Yes. Any video works as input; the sound is saved in the format you choose.")]),
    ("mp4-converter", "video", "mp4", "mp4", "MP4 Converter",
     "MP4 Converter - Convert Any Video to MP4 Free",
     "Convert any video to MP4: MKV, MOV, AVI, WebM, WMV, FLV, 3GP, MPG and more. Free, private, on phone and PC.",
     "Convert any video into MP4, the format that plays on every phone, computer, TV and website.",
     [("Which videos can I convert to MP4?", "MKV, MOV, AVI, WebM, WMV, FLV, 3GP, MPG, TS, M4V, OGV and more."),
      ("Can I change the resolution?", "Yes. Choose from 4K down to 240p in Resolution.")]),
    # ---- long-tail pages (added 2026-12-08) ----
    ("compress-video-for-whatsapp", "video", "mp4", "mp4", "Compress Video for WhatsApp",
     "Compress Video for WhatsApp - Send Big Videos Free",
     "Make a video small enough to send on WhatsApp, in good quality. Free, works on your phone, and the video is never uploaded.",
     "WhatsApp says your video is too big? Shrink it here in a few taps, then share it straight to your chat. The video stays on your phone.",
     [("What is WhatsApp's video size limit?", "Normal video messages can be up to 100 MB on a fast connection and 64 MB on a slow one, according to WhatsApp's help pages. A 480p MP4 at Small file quality is usually well under the limit, even for longer clips."),
      ("Can I send it as a document instead?", "Yes. Sending as a document allows much bigger files, but the person has to download it. Compressing first is faster for both of you.")],
     {"quality": "small", "res": "480", "fast": "0", "how": "How to compress a video for WhatsApp"}),
    ("compress-video-for-email", "video", "mp4", "mp4", "Compress Video for Email",
     "Compress Video for Email - Fit Gmail and Outlook Limits",
     "Shrink a video so it fits as an email attachment in Gmail, Outlook or Yahoo. Free and private, nothing is uploaded.",
     "Most email services only accept attachments of about 20 to 25 MB. Make your video small enough to attach in one step.",
     [("What size should I aim for?", "Gmail and Yahoo allow 25 MB and Outlook 20 MB in total per email. Aim for under 18 MB to be safe."),
      ("My video is still too big.", "Choose 360p, or keep only the part you need with the start and end times in More options.")],
     {"quality": "small", "res": "360", "fast": "0", "how": "How to compress a video for email"}),
    ("iphone-video-to-mp4", "mov", "mp4", "mp4", "iPhone Video to MP4",
     "iPhone Video to MP4 - Convert HEVC and MOV Free",
     "Convert iPhone videos (MOV, HEVC) to MP4 that plays on Windows, Android and every website. Free, no upload.",
     "iPhone videos are saved as MOV with HEVC, which many PCs and Android phones cannot play. Turn them into a normal MP4 that works everywhere.",
     [("Why won't my iPhone video play on Windows?", "Since iOS 11 iPhones record in HEVC (H.265). Windows needs a paid extension to play it. Converting to MP4 with H.264 removes the problem."),
      ("Can I stop my iPhone from using HEVC?", "Yes: Settings, Camera, Formats, Most Compatible. New videos are then saved as H.264.")],
     {"fast": "0", "how": "How to convert an iPhone video to MP4"}),
    ("screen-recording-to-mp4", "webm", "mp4", "mp4", "Screen Recording to MP4",
     "Screen Recording to MP4 - Convert WebM Recordings Free",
     "Convert screen recordings from browsers, OBS, Loom and phones to MP4. Sharp text, small files, no upload.",
     "Turn screen recordings into MP4 that plays in PowerPoint, on iPhone and in every editor, with text kept sharp.",
     [("Which recordings can I convert?", "WebM from Chrome and screen-recorder extensions, MKV from OBS, and MOV from Mac and iPhone screen recordings."),
      ("How do I keep text readable?", "Leave Resolution on Same as original and choose High quality.")],
     {"fast": "0", "how": "How to convert a screen recording to MP4"}),
    ("hevc-to-mp4", "hevc", "mp4", "mp4", "HEVC to MP4 (H.265 to H.264)",
     "HEVC to MP4 Converter - H.265 to H.264 Free",
     "Convert HEVC / H.265 videos to MP4 with H.264 so they play on any device and editor. Free, private, no upload.",
     "Convert H.265 (HEVC) videos into H.264 MP4, the most compatible video there is, for older PCs, TVs and editing apps.",
     [("What is the difference between H.265 and H.264?", "H.265 makes files about half the size at the same quality, but many devices cannot play it. H.264 is a little bigger and plays everywhere."),
      ("Will the file get bigger?", "Usually somewhat. Pick Medium or Small file quality to keep it close to the original size.")],
     {"fast": "0", "how": "How to convert HEVC to H.264 MP4"}),
    ("mov-to-mp3", "mov", "mp3", "mp3", "MOV to MP3 Converter",
     "MOV to MP3 Converter - Extract Audio from iPhone Video",
     "Extract the sound from MOV and iPhone videos as MP3. Free, fast and private, works on phone and PC.",
     "Save the audio of an iPhone or Mac MOV video as an MP3 you can play in any music app.",
     [("Does it work with iPhone videos?", "Yes. iPhone videos are MOV files; choose them from Photos or Files and convert."),
      ("Can I keep only part of the audio?", "Yes. Set a start and end time in More options.")]),
    ("avi-to-mp3", "avi", "mp3", "mp3", "AVI to MP3 Converter",
     "AVI to MP3 Converter - Free, No Upload",
     "Extract audio from AVI videos as MP3 for free. Works offline in your browser, nothing is uploaded.",
     "Pull the soundtrack, music or speech out of an AVI video and save it as MP3.",
     [("Is the audio re-encoded?", "If the AVI already has MP3 sound and Fast mode is on, it is copied exactly. Other audio is converted to MP3."),
      ("Can I convert several AVI files?", "Yes. Add them all and press Convert.")]),
    ("whatsapp-audio-to-mp3", "opus", "mp3", "mp3", "WhatsApp Audio to MP3",
     "WhatsApp Audio to MP3 - Convert Voice Notes (OPUS) Free",
     "Convert WhatsApp voice notes (.opus, .ogg) to MP3 that plays anywhere. Free, private, nothing is uploaded.",
     "WhatsApp voice notes are saved as OPUS files that many players and cars cannot open. Convert them to MP3 in seconds.",
     [("Where do I find WhatsApp voice notes?", "On Android they are in WhatsApp/Media/WhatsApp Voice Notes. On iPhone, open the chat, hold the voice note, choose Forward then Share and save it to Files."),
      ("Are my voice notes private?", "Yes. They are converted on your own phone and never uploaded anywhere.")]),
    ("ogg-to-mp3", "ogg", "mp3", "mp3", "OGG to MP3 Converter",
     "OGG to MP3 Converter - Free, Fast, Private",
     "Convert OGG Vorbis and Opus audio to MP3 for free. Plays on every phone, car and player. No upload.",
     "Change OGG audio from games, apps and recorders into MP3 that every device understands.",
     [("Are OGG files with Opus supported?", "Yes. Both Vorbis and Opus OGG files convert to MP3."),
      ("Which quality should I choose?", "High (192 kbps) for music, Medium (128 kbps) for speech.")]),
    ("mp3-to-wav", "mp3", "wav", "wav", "MP3 to WAV Converter",
     "MP3 to WAV Converter - Free, for Editing and CDs",
     "Convert MP3 to WAV for audio editors, CD burning and old devices. Free and private, nothing uploaded.",
     "Turn MP3 into uncompressed WAV for audio editors, CD burning software and devices that need WAV.",
     [("Will WAV sound better than the MP3?", "No. Converting cannot restore detail the MP3 removed, but WAV avoids any further loss while you edit."),
      ("Why is the WAV so much bigger?", "WAV is uncompressed: about 10 MB per minute of stereo sound.")]),
    ("mp4-to-m4a", "mp4", "m4a", "m4a", "MP4 to M4A Converter",
     "MP4 to M4A Converter - Extract AAC Audio Free",
     "Extract the AAC audio from MP4 videos as M4A, often with no quality loss. Free, private, no upload.",
     "Save the sound of an MP4 video as M4A, the audio format of iPhone and iTunes. Most MP4 files already contain AAC, so it is copied without loss.",
     [("Why choose M4A over MP3?", "M4A (AAC) sounds better than MP3 at the same size, and when the MP4 already has AAC sound it is copied exactly, with no quality loss."),
      ("Can I use M4A as an iPhone ringtone?", "Ringtones use the .m4r extension. Convert to M4A, rename the file to .m4r and keep it under 40 seconds.")]),
    ("remove-audio-from-video", "video", "mp4", "mp4", "Remove Audio from Video",
     "Remove Audio from Video - Mute Any Video Free",
     "Remove the sound from any video for free. Mute background noise or music in seconds, no upload, no watermark.",
     "Take the sound out of a video: background noise, music or voices. The picture is kept exactly as it is.",
     [("Does muting reduce video quality?", "No. With Fast mode on, the picture is copied without re-encoding, so only the sound is removed."),
      ("Can I keep the video format?", "Yes. Choose the same format as your video in the Video tab, for example MOV or MKV.")],
     {"mute": "1", "how": "How to remove audio from a video"}),
    ("cut-video", "video", "mp4", "mp4", "Cut Video Online",
     "Cut Video Online - Trim Video Free, No Upload",
     "Cut or trim a video online for free: keep only the part you need. Works on phone and computer, nothing is uploaded.",
     "Keep only the part of a video you need. Set where it should start and end, and save the trimmed clip.",
     [("How do I set the times?", "Write minutes and seconds like 1:30, or just seconds like 90. Leave End empty to keep everything until the end."),
      ("Is the cut exact?", "For an exact cut turn Fast mode off. With Fast mode on, the cut is instant but may start a moment earlier, at the nearest key frame.")],
     {"trim": "1", "how": "How to cut a video"}),
    ("resize-video", "video", "mp4", "mp4", "Resize Video",
     "Resize Video - Change Video Resolution Free (1080p, 720p, 480p)",
     "Change video resolution online for free: 4K to 1080p, 1080p to 720p, 480p and more. Private, no upload.",
     "Change a video's resolution, for example 4K to 1080p or 1080p to 720p, to save space or meet a site's limits.",
     [("Which resolution should I choose?", "1080p for TVs and YouTube, 720p for phones and social media, 480p when the file must be very small."),
      ("Can I make a video bigger?", "The converter only makes videos smaller. Enlarging cannot add detail and only makes the file bigger.")],
     {"res": "720", "fast": "0", "how": "How to resize a video"}),
    # ---- problem pages (added 2026-12-13, English only for now: not in the lang/*.py PAGES) ----
    ("whatsapp-video-not-supported", "video", "mp4", "mp4", "Fix \"Video Format Not Supported\" on WhatsApp",
     "WhatsApp Video Not Supported? Convert It to a Format WhatsApp Accepts",
     "WhatsApp says the file format is not supported? Convert the video to MP4 (H.264 + AAC) that WhatsApp always accepts. Free, on your phone, no upload.",
     "When WhatsApp refuses a video, the file is usually in a format it cannot send, such as HEVC, MKV or AVI. Convert it to a standard MP4 and send it again.",
     [("Why does WhatsApp say the format is not supported?", "WhatsApp sends videos as MP4 with H.264 video and AAC sound. Files in MKV, AVI or WMV, iPhone HEVC videos and videos with unusual sound tracks are often refused. Converting to standard MP4 fixes this."),
      ("It works now, but WhatsApp says the video is too big.", "Choose 480p and Small file before converting, or use the Compress Video for WhatsApp page, which has those settings ready.")],
     {"res": "720", "fast": "0", "how": "How to make a video WhatsApp accepts"}),
    ("video-not-playing-on-tv", "video", "mp4", "mp4", "Video Not Playing on TV? Convert It for Your TV",
     "Video Not Playing on TV or USB? Convert to a TV-Friendly MP4 Free",
     "TV says \"file not supported\" or plays no picture? Convert the video to MP4 with H.264 and AAC, the format almost every smart TV and USB player reads. Free, no upload.",
     "Smart TVs and USB players only read a few formats. If your TV skips the file, shows no picture or plays no sound, convert it to a 1080p MP4 that TVs understand.",
     [("Why won't my TV play the video from a USB stick?", "Most TVs need MP4 or MKV with H.264 video and AAC or MP3 sound. Videos in HEVC, AV1 or VP9, or with DTS sound, are often refused or play without sound or picture."),
      ("Which resolution should I choose for an older TV?", "Full HD (1080p) works on almost every TV. For very old TVs and car screens choose 720p.")],
     {"res": "1080", "fast": "0", "how": "How to convert a video for your TV"}),
    ("no-sound-in-video", "video", "mp4", "mp4", "Fix No Sound in Video",
     "No Sound in Video? Fix Silent MKV and MP4 Videos Free",
     "Video plays but there is no sound on your phone, TV or browser? Convert the sound track to AAC, which every device can play. Free, private, no upload.",
     "A video that plays without sound usually has an audio track your device cannot decode, such as AC3, E-AC3 or DTS. Converting it gives the video an AAC sound track that plays everywhere.",
     [("Why does my video play without sound?", "Films and TV recordings often carry Dolby (AC3, E-AC3) or DTS sound. Many phones, browsers and TVs cannot decode these, so the picture plays in silence. AAC sound works on every device."),
      ("Will this fix every silent video?", "It fixes videos whose sound is in an unsupported format. If the file has no audio track at all, there is no sound to recover.")],
     {"fast": "0", "how": "How to fix a video with no sound"}),
    ("video-for-powerpoint", "video", "mp4", "mp4", "Convert Video for PowerPoint",
     "Video Won't Play in PowerPoint? Convert It to MP4 Free",
     "Make any video play in PowerPoint: convert it to MP4 with H.264 video and AAC sound, the format Microsoft recommends. Free, no upload.",
     "PowerPoint plays MP4 with H.264 video and AAC sound most reliably. Convert your video before inserting it and it will play in the presentation on any PC.",
     [("Why won't my video play in PowerPoint?", "PowerPoint relies on the video codecs installed in Windows or macOS. MKV, FLV, WebM, HEVC and old AVI files often fail. MP4 with H.264 and AAC plays on every computer."),
      ("How do I keep the presentation file small?", "Choose 720p and Medium quality. The video is stored inside the .pptx file, so a smaller video means a smaller presentation.")],
     {"res": "1080", "fast": "0", "how": "How to convert a video for PowerPoint"}),
    ("compress-video-for-discord", "video", "mp4", "mp4", "Compress Video for Discord",
     "Compress Video for Discord - Fit the Upload Limit Free",
     "Make a video small enough to upload to Discord without Nitro. Free, private, and the video never leaves your device.",
     "Discord only lets free accounts upload small files. Shrink your clip here so it fits, then drop it straight into the chat.",
     [("What is Discord's upload limit?", "Free accounts have a small limit (20 MB at the time of writing, and 10 MB before that); Nitro allows much bigger files. Check the size shown after converting before you upload."),
      ("My clip is still too big for Discord.", "Choose 360p, or cut the clip to the part you want with the start and end times in More options. Shorter clips shrink the most.")],
     {"quality": "small", "res": "480", "fast": "0", "how": "How to compress a video for Discord"}),
    ("video-for-instagram", "video", "mp4", "mp4", "Convert Video for Instagram Reels",
     "Convert Video for Instagram Reels and Stories - MP4 1080p Free",
     "Convert any video to the MP4 format Instagram likes best: H.264, AAC sound, 1080p. Free, works on your phone, no upload.",
     "Instagram works best with MP4 videos in H.264 and AAC at 1080p. Convert your clip before posting so Reels and Stories upload without errors.",
     [("Why does Instagram fail to upload my video?", "Instagram can refuse files in MKV, AVI or HEVC, or videos with unusual sound. A 1080p MP4 with H.264 and AAC uploads reliably."),
      ("Does the converter make my video 9:16?", "No. It keeps the shape of your video. If you need a vertical crop, adjust it in Instagram's editor after uploading.")],
     {"quality": "high", "res": "1080", "fast": "0", "how": "How to convert a video for Instagram"}),
    ("extract-audio-from-video", "video", "mp3", "mp3", "Extract Audio from Video",
     "Extract Audio from Video - Save the Sound as MP3 Free",
     "Extract the audio from any video and save it as MP3, M4A or WAV. Free, works on phone and PC, and your video is never uploaded.",
     "Save only the sound of a video: a song, a speech, a lecture or a voice message. Choose MP3 for listening, M4A to keep the original quality, or WAV for editing.",
     [("Which audio format should I choose?", "MP3 plays everywhere. M4A often keeps the original sound exactly, because many videos already contain AAC audio. WAV is best when you will edit the sound."),
      ("Can I extract only part of the audio?", "Yes. Open More options and set a start and end time, for example 2:10 to 4:30.")],
     {"how": "How to extract audio from a video"}),
    ("video-not-playing-on-android", "video", "mp4", "mp4", "Video Not Playing on Android? Fix It",
     "Video Not Playing on Android? Convert It to MP4 Free",
     "Android phone says it can't play this video? Convert it to MP4 with H.264, which every Android phone plays. Free, in your browser, no upload.",
     "Some Android phones cannot play iPhone HEVC videos, MKV films or old AVI files. Convert the video here, on the same phone, into an MP4 that plays in any gallery app.",
     [("Why can't my Android phone play this video?", "Cheaper and older Android phones often lack HEVC (H.265) support, and some gallery apps do not open MKV, AVI or WMV files. MP4 with H.264 works on every Android phone."),
      ("Can I convert it on the phone itself?", "Yes. Open this page in Chrome on the phone, tap the box to choose the video and press Convert. Nothing is uploaded.")],
     {"fast": "0", "how": "How to fix a video that won't play on Android"}),
]
PROBLEMS = {"whatsapp-video-not-supported", "video-not-playing-on-tv", "no-sound-in-video", "video-for-powerpoint",
            "compress-video-for-discord", "video-for-instagram", "extract-audio-from-video", "video-not-playing-on-android"}

GENERIC_FAQ = [
    ("Is K.Noor Converter free?", "Yes, completely free, with no sign-up, no watermark and no daily limit."),
    ("Are my files uploaded to a server?", "No. The conversion runs inside your browser on your own phone or computer. Your files are never sent anywhere."),
    ("Does it work on iPhone and Android?", "Yes. It works in Chrome, Safari, Edge and Firefox on phones, tablets and computers. You can also install it like an app."),
    ("Is there a file size limit?", "There is no fixed limit. Computers handle several gigabytes; on phones, files under about 1 GB work best."),
]

# Pages with their own text in notes.py get only this one shared question.
SHORT_FAQ = [GENERIC_FAQ[1]]

KIND_OF = {k: "audio" for k in ["mp3", "wav", "m4a", "flac", "aac", "ogg", "opus", "wma"]}
KIND_OF.update({"gif": "gif", "webp": "gif"})

# ---------------- helpers ----------------
e = html.escape

def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"

def ads_head():
    if not ADSENSE_CLIENT:
        return ""
    return f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>'

def security_headers():
    """_headers file: Cloudflare adds these to every page and file.

    The Content-Security-Policy lists every outside source the site uses:
    the ffmpeg engine (jsDelivr), Google Fonts and Cloudflare Web Analytics.
    'wasm-unsafe-eval' lets the browser run the ffmpeg WebAssembly engine;
    'unsafe-inline' is for the small inline string script on translated pages.
    With AdSense on, ads load from many Google hosts, so the policy opens
    scripts, frames, images and connections to any https source.
    """
    ads = bool(ADSENSE_CLIENT)
    https = " https:" if ads else ""
    csp = "; ".join([
        "default-src 'self'",
        "script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval' https://static.cloudflareinsights.com" + https,
        "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com",
        "font-src 'self' https://fonts.gstatic.com",
        "img-src 'self' data: blob:" + https,
        "media-src 'self' blob:",
        "connect-src 'self' blob: data: https://cdn.jsdelivr.net https://cloudflareinsights.com" + https,
        "worker-src 'self' blob:",
        "frame-src " + ("https:" if ads else "'none'"),
        "object-src 'none'",
        "base-uri 'self'",
        "form-action 'self'",
        "frame-ancestors 'none'",
        "manifest-src 'self'",
        "upgrade-insecure-requests",
    ])
    return "\n".join([
        "/*",
        f"  Content-Security-Policy: {csp}",
        "  Strict-Transport-Security: max-age=31536000; includeSubDomains",
        "  X-Content-Type-Options: nosniff",
        "  X-Frame-Options: DENY",
        "  Referrer-Policy: strict-origin-when-cross-origin",
        "  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=(), interest-cohort=()",
        "  Cross-Origin-Opener-Policy: same-origin",
        "",
    ])

def ad(slot):
    """Ad box; empty until AdSense is set up."""
    if not ADSENSE_CLIENT:
        return ""
    sid = ADSENSE_SLOTS.get(slot, "")
    slot_attr = f' data-ad-slot="{sid}"' if sid else ""
    return (f'<div class="ad"><ins class="adsbygoogle" style="display:block" data-ad-client="{ADSENSE_CLIENT}"{slot_attr} '
            f'data-ad-format="auto" data-full-width-responsive="true"></ins><script>(adsbygoogle=window.adsbygoogle||[]).push({{}});</script></div>')

def faq_html(items, lang="en"):
    return '<section class="content faq"><h2>' + UI[lang]["questions"] + '</h2>' + "".join(
        f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in items) + "</section>"

def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def app_ld(name, desc, url, lang="en"):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "url": url, "inLanguage": lang,
            "description": desc, "applicationCategory": "MultimediaApplication", "operatingSystem": "Any",
            "browserRequirements": "Requires a modern browser with WebAssembly",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "publisher": {"@type": "Organization", "name": "K.Noor Tools"}}

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}

def url_of(path):
    return BASE_URL + (path + "/" if path else "")

def page(path, *, title, desc, main, ld=(), body_attrs="", app=False, lang="en", alts=None):
    """path '' = home, 'mkv-to-mp4' = /mkv-to-mp4/, 'ar/mkv-to-mp4' = Arabic page.
    alts = {language: path} when the page exists in every language."""
    t = UI[lang]
    M = L[lang]
    depth = len([p for p in path.split("/") if p])
    root = "../" * depth if depth else "./"
    home = root + prefix(lang)
    canonical = url_of(path)
    if alts:
        hreflang = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{url_of(alts[c])}">' for c in LANG_ORDER if c in alts) + \
                   f'\n<link rel="alternate" hreflang="x-default" href="{url_of(alts["en"])}">'
    else:
        hreflang = ""
    items = []
    for c in LANG_ORDER:
        target = alts.get(c, prefix(c).rstrip("/")) if alts else prefix(c).rstrip("/")
        href = root + (target + "/" if target else "")
        cur = ' aria-current="true"' if c == lang else ""
        items.append(f'<a href="{href}" hreflang="{c}" lang="{c}"{cur}>{L[c].NAME}</a>')
    lang_menu = ('<details class="lang-menu"><summary aria-label="Language"><svg viewBox="0 0 24 24" aria-hidden="true">'
                 '<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/>'
                 '<path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3Z" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'
                 f'<span>{M.NAME}</span></summary><div class="lang-list">' + "".join(items) + "</div></details>")
    top_right = (f'<span id="engine" class="pill">{t["engine_idle"]}</span>'
                 f'<button id="installBtn" class="btn ghost small" hidden>{t["install"]}</button>') if app else \
                f'<a class="btn primary small" href="{home}">{t["open_conv"]}</a>'
    strings = f'<script>window.KNC_STR={json.dumps(M.JS, ensure_ascii=False)}</script>' if (app and M.JS) else ""
    scripts = strings + f'<script type="module" src="{root}app.js"></script>' if app else \
              f"<script>if('serviceWorker' in navigator)navigator.serviceWorker.register('{root}sw.js').catch(()=>{{}})</script>"
    out = TEMPLATE
    for k, v in {
        "title": e(title), "desc": e(desc), "canonical": canonical, "base": BASE_URL,
        "lang": lang, "dir": M.DIR, "hreflang": hreflang, "lang_menu": lang_menu,
        "locale": M.LOCALE, "home": home, "font_extra": M.FONT,
        "ads_head": ads_head(), "jsonld": "\n".join(jsonld(x) for x in ld), "body_attrs": body_attrs,
        "top_right": top_right, "main": main.replace("{{root}}", root).replace("{{home}}", home),
        "year": str(YEAR), "scripts": scripts, "root": root,
    }.items():
        out = out.replace("{{" + k + "}}", v)
    for k, v in t.items():
        if isinstance(v, str):
            out = out.replace("{{t:" + k + "}}", v)
    dest = OUT / path / "index.html" if path else OUT / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding="utf-8")
    return canonical

def app_block(h1, lead, drop_title=None, lang="en"):
    t = UI[lang]
    b = APP_BLOCK
    for k, v in {"h1": e(h1), "lead": e(lead), "drop_title": drop_title or t["drop"], "drop_sub": e(t["drop_sub"])}.items():
        b = b.replace("{{" + k + "}}", v)
    for k, v in t.items():
        if isinstance(v, str):
            b = b.replace("{{t:" + k + "}}", v)
    return b

def h1_of(p, lang):
    return p[4] if lang == "en" else L[lang].PAGES[p[0]][0]

def related(slug, src, dst, n=8, lang="en"):
    """Links to other converters, preferring the same source or target."""
    others = [p for p in PAGES if p[0] != slug and (lang == "en" or p[0] in L[lang].PAGES)]
    others.sort(key=lambda p: (not (p[1] == src or p[2] == dst), PAGES.index(p)))
    return '<section class="content"><h2>' + UI[lang]["more_conv"] + '</h2><div class="links">' + "".join(
        f'<a href="{{{{home}}}}{p[0]}/">{e(h1_of(p, lang))}</a>' for p in others[:n]) + "</div></section>"

def problems_block(lang):
    """Links to the 'fix a video problem' pages that exist in this language."""
    ps = [p for p in PAGES if p[0] in PROBLEMS and (lang == "en" or p[0] in L[lang].PAGES)]
    if not ps:
        return ""
    return ('<section class="content"><h2>' + UI[lang]["fix_problem"] + '</h2><div class="links">'
            + "".join(f'<a href="{{{{home}}}}{p[0]}/">{e(h1_of(p, lang))}</a>' for p in ps) + "</div></section>")

# Guides on knoortools.com that exist in this language (written in site-repo/guides-src/langs.py).
AUDIO_SRC = ("audio", "mp3", "wav", "m4a", "flac", "ogg", "aac", "opus", "wma", "amr")
GUIDES = {
    "ja": ("動画のガイド", [
        ("usb-video-not-playing-on-tv", "USBメモリの動画がテレビで再生できないときの原因と直し方"),
        ("video-formats-explained", "MP4、MKV、MOV、AVIの違いとは？動画形式をやさしく解説"),
        ("video-file-size-calculator", "動画のファイルサイズを計算する方法：1分で何MBになる？"),
    ]),
    "id": ("Panduan video", [
        ("send-large-video-on-whatsapp", "Cara mengirim video besar di WhatsApp tanpa pecah"),
        ("usb-video-not-playing-on-tv", "Video dari flashdisk tidak bisa diputar di TV? Ini penyebab dan solusinya"),
        ("video-formats-explained", "Perbedaan MP4, MKV, MOV dan AVI: mana yang sebaiknya dipakai?"),
    ]),
    "fr": ("Guides vidéo", [
        ("send-large-video-on-whatsapp", "Comment envoyer une vidéo trop lourde sur WhatsApp"),
        ("usb-video-not-playing-on-tv", "Votre télé ne lit pas la vidéo d'une clé USB ? Causes et solutions"),
        ("video-formats-explained", "MP4, MKV, MOV ou AVI : quelle différence et lequel choisir ?"),
    ]),
    "hi": ("वीडियो गाइड", [
        ("send-large-video-on-whatsapp", "व्हाट्सऐप पर बड़ा वीडियो कैसे भेजें"),
        ("usb-video-not-playing-on-tv", "पेन ड्राइव का वीडियो टीवी पर क्यों नहीं चलता? कारण और हल"),
        ("video-formats-explained", "MP4, MKV, MOV और AVI में क्या फ़र्क है? कौन सा चुनें"),
    ]),
}

def guides_block(lang, src=None):
    """Links to the video guides. Pages that start from a sound file do not get them."""
    if lang not in GUIDES or src in AUDIO_SRC:
        return ""
    head, gs = GUIDES[lang]
    return ('<section class="content"><h2>' + e(head) + '</h2><div class="links">'
            + "".join(f'<a href="https://knoortools.com/guides/{lang}/{g}">{e(t)}</a>' for g, t in gs) + "</div></section>")

def steps(src_name, dst, heading=None, lang="en"):
    t = UI[lang]
    dname = F[dst][0]
    heading = heading or t["how"].format(src=src_name, dst=dname)
    return ('<section class="content"><h2>' + e(heading) + '</h2><ol class="steps">'
            + "".join("<li>" + st.format(src=e(src_name), dst=e(dname)) + "</li>" for st in t["steps"])
            + '</ol></section>')

def notes_html(slug, lang="en"):
    notes = NOTES.get(slug, []) if lang == "en" else NOTES_L.get((lang, slug), [])
    return "".join(f'<section class="content notes"><h2>{e(h)}</h2>{b}</section>' for h, b in notes)

def about_formats(src, dst, lang="en"):
    parts = []
    for k in (src, dst):
        if k in F:
            text = F[k][1] if lang == "en" else L[lang].F[k]
            parts.append(f"<div><h3>{e(UI[lang]['what_is'].format(x=F[k][0]))}</h3><p>{e(text)}</p></div>")
    return '<section class="content cols">' + "".join(parts) + "</section>" if parts else ""

# ---------------- build ----------------
def build():
    urls = []
    # home
    home_faq = [
        ("Which formats can I convert?", "Video: MP4, MKV, MOV, WebM, AVI, M4V, FLV, WMV, 3GP, MPG, TS and OGV. Audio: MP3, M4A, WAV, FLAC, AAC, OGG, OPUS and WMA. You can also make GIF and animated WebP from any video."),
        ("Why is it so fast for some files?", "With Fast mode on, the converter copies the video into the new format without re-encoding when the codecs allow it. MKV to MP4, for example, often takes only seconds."),
    ] + GENERIC_FAQ
    home_title = "Free Video Converter - MP4, MKV, MOV, AVI, MP3, GIF | K.Noor Converter"
    home_desc = "Convert videos between any format for free: MP4, MKV, MOV, AVI, WebM, MP3, GIF and more. Works on phone and computer, offline too. Files never leave your device."
    main = (app_block("Free Video Converter", "Convert any video or audio file on your phone or computer. Fast, private and free, with nothing uploaded.")
            + ad("top")
            + '<section class="content"><h2>Popular converters</h2><div class="links">'
            + "".join(f'<a href="{{{{root}}}}{p[0]}/">{e(p[4])}</a>' for p in PAGES[:16])
            + f'<a href="{{{{root}}}}converters/"><b>All converters &rarr;</b></a></div></section>'
            + problems_block("en")
            + '<section class="content cols3">'
              '<div><h3>Private by design</h3><p>Your videos are converted inside your own browser. Nothing is uploaded, so private family videos and work files stay on your device.</p></div>'
              '<div><h3>Every common format</h3><p>Convert between 12 video formats and 8 audio formats, pull the sound out of a video, or turn a clip into a GIF.</p></div>'
              '<div><h3>Phone and computer</h3><p>Works on Android, iPhone, Windows and Mac. Install it from your browser and it opens like an app, even offline.</p></div>'
              "</section>"
            + ad("content") + faq_html(home_faq))
    urls.append(page("", title=home_title, desc=home_desc, main=main, app=True, alts=alts_for(""),
                     ld=[app_ld("K.Noor Converter", home_desc, BASE_URL), faq_ld(home_faq)]))

    for c in LANG_ORDER[1:]:
        H, t = L[c].HOME, UI[c]
        l_faq = H["faq"] + L[c].GENERIC_FAQ
        main = (app_block(H["h1"], H["lead"], lang=c) + ad("top")
                + '<section class="content"><h2>' + t["popular"] + '</h2><div class="links">'
                + "".join(f'<a href="{{{{home}}}}{p[0]}/">{e(h1_of(p, c))}</a>' for p in PAGES[:16])
                + f'<a href="{{{{home}}}}converters/"><b>{t["all_conv_link"]}</b></a></div></section>'
                + problems_block(c) + guides_block(c)
                + '<section class="content cols3">' + "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in H["cols"]) + "</section>"
                + ad("content") + faq_html(l_faq, c))
        urls.append(page(c, title=H["title"], desc=H["desc"], main=main, app=True, lang=c, alts=alts_for(""),
                         ld=[app_ld(H["app_name"], H["desc"], url_of(c), c), faq_ld(l_faq)]))

    # conversion pages
    for p in PAGES:
        slug, src, dst, fmt, h1, title, desc, lead, faqs = p[:9]
        extras = dict(p[9]) if len(p) > 9 else {}
        how = extras.pop("how", None)
        preset = {"fmt": fmt, **extras}
        attrs = "".join(f' data-preset-{k}="{e(v)}"' for k, v in preset.items())
        src_name = F[src][0] if src in F else ("audio" if src == "audio" else "video")
        drop_title = f"Drop your {e(src_name)} files here or <u>tap to choose</u>" if src in F else "Drop your files here or <u>tap to choose</u>"
        items = faqs + (SHORT_FAQ if slug in NOTES else GENERIC_FAQ)
        main = (app_block(h1, lead, drop_title=drop_title)
                + ad("top") + steps(src_name, dst, how) + notes_html(slug) + about_formats(src, dst) + ad("content")
                + faq_html(items) + related(slug, src, dst))
        url = BASE_URL + slug + "/"
        urls.append(page(slug, title=title, desc=desc, main=main, app=True, body_attrs=attrs, alts=alts_for(slug, langs_of(slug)),
                         ld=[app_ld(h1, desc, url), faq_ld(items), crumbs_ld([("Converter", BASE_URL), (h1, url)])]))

        # translated versions
        for c in langs_of(slug)[1:]:
            a = L[c].PAGES[slug]
            a_h1, a_title, a_desc, a_lead, a_faqs = a[:5]
            a_how = a[5] if len(a) > 5 else None
            t = UI[c]
            a_src = F[src][0] if src in F else (t["generic_audio"] if src == "audio" else t["generic_video"])
            a_drop = t["drop_src"].format(src=e(a_src)) if src in F else t["drop_any"]
            a_items = a_faqs + ([L[c].GENERIC_FAQ[1]] if (c, slug) in NOTES_L else L[c].GENERIC_FAQ)
            main = (app_block(a_h1, a_lead, drop_title=a_drop, lang=c)
                    + ad("top") + steps(a_src, dst, a_how, c) + notes_html(slug, c) + about_formats(src, dst, c) + ad("content")
                    + faq_html(a_items, c) + guides_block(c, src) + related(slug, src, dst, lang=c))
            a_url = url_of(prefix(c) + slug)
            urls.append(page(prefix(c) + slug, title=a_title, desc=a_desc, main=main, app=True, body_attrs=attrs, lang=c,
                             alts=alts_for(slug, langs_of(slug)),
                             ld=[app_ld(a_h1, a_desc, a_url, c), faq_ld(a_items),
                                 crumbs_ld([(t["crumb"], url_of(c)), (a_h1, a_url)])]))

    # all converters
    TOOLS = ("video-compressor", "compress-video-for-whatsapp", "compress-video-for-email", "cut-video", "resize-video", "remove-audio-from-video")
    conv = [p for p in PAGES if p[0] not in TOOLS and p[0] not in PROBLEMS]
    groups = [("Convert to MP4", [p for p in conv if p[2] == "mp4"]),
              ("Convert video to other formats", [p for p in conv if p[2] in ("webm", "avi", "mov", "mkv")]),
              ("Audio and MP3", [p for p in conv if p[2] in ("mp3", "wav", "m4a")]),
              ("GIF", [p for p in conv if p[2] == "gif"]),
              ("Video tools", [p for p in PAGES if p[0] in TOOLS]),
              ("Fix a video problem", [p for p in PAGES if p[0] in PROBLEMS])]
    main = ('<div class="hero"><h1>All converters</h1><p class="lead">Every converter uses the same private engine: pick the one that matches your files, or use the main converter and choose any format.</p></div>'
            + "".join(f'<section class="content"><h2>{e(g)}</h2><div class="links">' + "".join(
                f'<a href="{{{{root}}}}{p[0]}/">{e(p[4])}</a>' for p in ps) + "</div></section>" for g, ps in groups))
    urls.append(page("converters", title="All Converters | K.Noor Converter", alts=alts_for("converters"),
                     desc="All free K.Noor converters: MP4, MKV, MOV, AVI, WebM, MP3, WAV, GIF and more. No upload, works on phone and PC.", main=main))
    for c in LANG_ORDER[1:]:
        H, t = L[c].HOME, UI[c]
        main = (f'<div class="hero"><h1>{t["all_conv"]}</h1><p class="lead">{e(H["conv_lead"])}</p></div>'
                + "".join(f'<section class="content"><h2>{e(g)}</h2><div class="links">' + "".join(
                    f'<a href="{{{{home}}}}{p[0]}/">{e(h1_of(p, c))}</a>' for p in ps if p[0] in L[c].PAGES) + "</div></section>"
                    for g, (_, ps) in zip(H["groups"], groups)) + problems_block(c))
        urls.append(page(c + "/converters", title=H["conv_title"], desc=H["conv_desc"], main=main,
                         lang=c, alts=alts_for("converters")))

    # legal and info pages
    def doc(path, title, desc, body):
        return page(path, title=f"{title} | K.Noor Converter", desc=desc,
                    main=f'<article class="doc"><h1>{e(title)}</h1>{body}</article>')

    urls.append(doc("about", "About K.Noor Converter",
        "K.Noor Converter is a free, private video and audio converter by K.Noor Tools that works on phone and computer.",
        "<p>K.Noor Converter is a free tool for converting video and audio files between formats. It is made by <b>K.Noor Tools</b>, a small software studio that builds simple, useful apps for people and small businesses.</p>"
        "<h2>What makes it different</h2><ul>"
        "<li><b>Nothing is uploaded.</b> Most online converters send your video to their servers. K.Noor Converter runs the conversion inside your own browser, so your files stay on your device.</li>"
        "<li><b>Works everywhere.</b> One app for Android, iPhone, Windows and Mac. Install it from the browser and it works offline.</li>"
        "<li><b>Free.</b> No account, no watermark and no limit on how many files you convert. The site is supported by advertising.</li></ul>"
        "<h2>How it works</h2><p>The converter uses FFmpeg, the open-source engine behind many professional video tools, compiled to WebAssembly so it can run in a web browser. The first time you convert, your browser downloads the engine (about 32 MB) once and keeps it for next time.</p>"
        f"<h2>Open source</h2><p>FFmpeg is licensed under the LGPL/GPL. The converter engine used here is <a href=\"https://github.com/ffmpegwasm/ffmpeg.wasm\" rel=\"noopener\">ffmpeg.wasm</a>. See the <a href=\"{{{{root}}}}terms/\">Terms</a> for details.</p>"
        f"<h2>Other tools</h2><p>Visit the <a href=\"{MAIN_SITE}\" rel=\"noopener\">K.Noor Tools website</a> for our other apps.</p>"))

    urls.append(doc("privacy", "Privacy Policy",
        "Privacy policy of K.Noor Converter: your files are never uploaded. Information about cookies and advertising.",
        f"<p class=\"muted\">Last updated: {UPDATED}</p>"
        "<p>This policy explains what information K.Noor Converter (\"we\", \"the site\") handles when you use it.</p>"
        "<h2>Your files</h2><p>Files you convert are processed entirely inside your web browser on your own device. They are <b>never uploaded</b> to our servers or to anyone else, and we cannot see them. Converted files exist only in your browser's memory until you download them or close the page.</p>"
        "<h2>Information stored on your device</h2><p>The site saves your last chosen format and settings in your browser's local storage, and stores the app files and conversion engine in the browser cache so the converter loads faster and works offline. This information stays on your device and you can delete it by clearing your browser's site data.</p>"
        "<h2>Usage statistics</h2><p>To see how the site is used we count visits with Cloudflare Web Analytics, which does not use cookies or track you across sites. When a conversion finishes, the site also adds one to an anonymous counter that records only the date, the source and target format (for example MKV to MP4) and the page language. No file name, file content, cookie, IP address or other identifier is stored with it.</p>"
        "<h2>Advertising</h2><p>We use Google AdSense to show ads, which keeps the converter free. Google and its partners use cookies to show ads based on your previous visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visits to this site and other sites on the Internet.</p>"
        "<p>You can opt out of personalised advertising by visiting <a href=\"https://www.google.com/settings/ads\" rel=\"noopener\">Google Ads Settings</a>, or opt out of some third-party vendors' cookies at <a href=\"https://www.aboutads.info/choices/\" rel=\"noopener\">aboutads.info</a>. To learn more, see <a href=\"https://policies.google.com/technologies/partner-sites\" rel=\"noopener\">how Google uses information from sites that use its services</a>.</p>"
        "<p>Visitors in the European Economic Area, the United Kingdom and Switzerland are asked for consent before personalised ads are shown.</p>"
        "<h2>Hosting and fonts</h2><p>The site is served by our hosting provider, which may keep standard server logs (such as IP address, browser type and time of visit) for security and operation. Fonts are loaded from Google Fonts, and the conversion engine file is downloaded once from the jsDelivr content network. Neither receives your files.</p>"
        "<h2>Children</h2><p>The site is not directed at children under 13 and we do not knowingly collect information from them.</p>"
        "<h2>Changes</h2><p>We may update this policy. The date at the top shows the latest version.</p>"
        f"<h2>Contact</h2><p>Questions about privacy? Reach us through the <a href=\"{{{{root}}}}contact/\">contact page</a>.</p>"))

    urls.append(doc("terms", "Terms of Use",
        "Terms of use of K.Noor Converter, a free video and audio converter.",
        f"<p class=\"muted\">Last updated: {UPDATED}</p>"
        "<p>By using K.Noor Converter you agree to these terms.</p>"
        "<h2>Use of the service</h2><p>K.Noor Converter is provided free of charge for converting video and audio files. You may use it for personal and commercial purposes.</p>"
        "<h2>Your content</h2><p>You are responsible for the files you convert. Only convert files that you own or have the right to use. Do not use the converter to infringe copyright or break any law.</p>"
        "<h2>No warranty</h2><p>The converter is provided \"as is\", without any warranty. We do our best to make it reliable, but we cannot guarantee that every file will convert correctly. Keep your original files until you have checked the converted ones.</p>"
        "<h2>Limitation of liability</h2><p>To the extent allowed by law, K.Noor Tools is not liable for any loss of data, files or profits arising from the use of the site.</p>"
        "<h2>Open-source software</h2><p>The conversion engine is <a href=\"https://github.com/ffmpegwasm/ffmpeg.wasm\" rel=\"noopener\">ffmpeg.wasm</a>, based on <a href=\"https://ffmpeg.org\" rel=\"noopener\">FFmpeg</a>, and includes components licensed under the GNU LGPL and GPL, including x264. Their licences and source code are available from those projects.</p>"
        "<h2>Changes</h2><p>We may change these terms or the service at any time.</p>"))

    urls.append(doc("contact", "Contact",
        "Contact K.Noor Tools about K.Noor Converter: questions, problems and business enquiries.",
        "<p>Found a file that will not convert, have an idea, or want a custom app for your business? We would like to hear from you.</p>"
        f"<p><a class=\"btn primary\" href=\"{WHATSAPP}\" rel=\"noopener\">Message us on WhatsApp</a></p>"
        "<p>When reporting a problem, please tell us the file type, the format you chose, your device and browser, and the error message shown.</p>"
        f"<p>See our other apps on the <a href=\"{MAIN_SITE}\" rel=\"noopener\">K.Noor Tools website</a>.</p>"))

    # sitemap + robots
    today = datetime.date.today().isoformat()
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}sitemap.xml\n", encoding="utf-8")
    if ADSENSE_CLIENT:
        pub = ADSENSE_CLIENT.replace("ca-", "")
        (OUT / "ads.txt").write_text(f"google.com, {pub}, DIRECT, f08c47fec0942fa0\n", encoding="utf-8")
    (OUT / "_headers").write_text(security_headers(), encoding="utf-8")
    print(f"built {len(urls)} pages into {OUT}")

if __name__ == "__main__":
    build()
