# K.Noor Converter

Free video and audio converter that runs entirely in the browser, on phone and computer. Files are never uploaded.

Live: https://converter.knoortools.com

- 12 video formats (MP4, MKV, MOV, WebM, AVI, M4V, FLV, WMV, 3GP, MPG, TS, OGV), 8 audio formats, GIF and animated WebP
- Resolution, quality, trim, remove sound, and a fast mode that copies streams without re-encoding when possible
- Installable PWA that works offline after the first load

## How it is built

- `src/` holds the page template, the converter block and `build.py`, which writes the home page, one page per conversion (`/mkv-to-mp4/` and so on), the info pages, `sitemap.xml` and `robots.txt`. The generated HTML is committed so the site needs no build step to host.
- `app.js` drives [ffmpeg.wasm](https://github.com/ffmpegwasm/ffmpeg.wasm) (`vendor/`). The 32 MB engine is loaded from jsDelivr.
- `sw.js` caches the app and the engine for offline use.

To change pages: edit `src/`, then run

```
py src/build.py
```

Set `BASE_URL` and, once approved, `ADSENSE_CLIENT` at the top of `src/build.py`.

## Licence

GPL-3.0. The bundled ffmpeg.wasm and FFmpeg engine include components under the LGPL and GPL (including x264).

&copy; K.Noor Tools
