"""Extra text written for one page only (English). build.py puts it after the steps and then leaves out
the general questions that every page shares, so these pages do not read alike.
Values are HTML: a list of (heading, body)."""
T = lambda head, *rows: ('<div class="tw"><table><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr>"
    + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table></div>")
GUIDE = "https://knoortools.com/guides/"

NOTES = {
"mp4-to-mp3": [
 ("Which quality should you pick?",
  T(("Setting", "MP3 bitrate", "One hour", "Good for"),
    ("High", "192 kbps", "86 MB", "Music"),
    ("Medium", "128 kbps", "58 MB", "Lectures, podcasts"),
    ("Small file", "96 kbps", "43 MB", "Speech on a phone with little space"))
  + "<p>A higher number cannot add detail that the video never had. Most phone videos carry sound at 96 to 192 kbps, so High is already enough.</p>"),
 ("When MP3 is the wrong choice",
  "<p>The sound inside an MP4 is normally AAC, and turning it into MP3 compresses it a second time. You won't hear that in speech. If you want an exact copy, convert to <a href=\"{{root}}mp4-to-m4a/\">M4A</a> with Fast mode on: the original sound is moved into a new file without any change. For editing, use <a href=\"{{root}}mp4-to-wav/\">WAV</a>, so that nothing more is lost while you work.</p>"),
 ("Respect the owner",
  "<p>Use this for your own recordings, lessons you may keep, or sound you have permission to use. Buying a song or streaming it is the right way to get music.</p>")],

"video-to-mp3": [
 ("Get the sound out of a long recording",
  "<p>For a two-hour lecture you rarely need everything. Open More options and type the start and end time. Taking out only the part you need also finishes sooner, because the converter skips the rest.</p>"),
 ("Voice notes, lectures and interviews",
  "<p>For one person speaking, Medium is plenty. If the room was noisy, make the MP3 at High quality and clean it afterwards, because noise removal works better on sound that has been compressed less. Our guide explains <a href=\"" + GUIDE + "remove-background-noise-from-recording\">how to remove background noise</a> without making the voice sound robotic.</p>"),
 ("If the MP3 is silent",
  "<p>Some videos have no sound track at all, for example many screen recordings and slow-motion clips. The converter tells you when that is the case. If the video has several sound tracks, such as a film in two languages, the first one is used.</p>")],

"mkv-to-mp4": [
 ("Two ways an MKV becomes an MP4",
  T(("What is inside the MKV", "What the converter does", "Speed"),
    ("H.264 or HEVC video, AAC sound", "Copies both, unchanged", "Seconds"),
    ("H.264 video, DTS sound", "Copies the picture and converts only the sound", "Quick"),
    ("Older or unusual video", "Compresses the picture again", "Slow; may take as long as the film"))
  + "<p>You don't need to know which one you have. Leave Fast mode on and the converter decides.</p>"),
 ("It converted, but my TV shows a black screen",
  "<p>Then the MKV probably held HEVC video. Fast mode copied it exactly, and the TV can't read it inside an MP4 either. Switch Fast mode off and convert again. The picture is then made in H.264, which older TVs and phones understand. Do the same if the picture is fine but there is no sound: Dolby sound is copied in Fast mode, and some phones cannot play it.</p>"),
 ("What gets left behind",
  "<p>An MKV can carry several languages, subtitles and chapters. The MP4 made here has the main video and the first sound track. If the film starts in the wrong language, that is the first track in the file. Keep the MKV until you have watched a few minutes of the result.</p>"),
 ("Do you need to convert at all?",
  "<p>On a computer, the free VLC player opens MKV directly. Convert when the file has to work on an iPhone, a TV or in an editing app. The guide <a href=\"" + GUIDE + "video-formats-explained\">MP4, MKV, MOV or AVI</a> explains the difference.</p>")],

"mov-to-mp4": [
 ("Why a MOV fails on Windows and Android",
  "<p>MOV and MP4 are close relatives. The file type is seldom the real trouble. New iPhones record in HEVC, and that is what a Windows PC or an older Android phone can't show. This leads to a simple rule:</p>"
  + T(("Where will you use it?", "Fast mode"),
      ("Mac, iPhone, newer phones", "On: takes seconds and changes nothing"),
      ("Windows PC, older Android, a school or office projector", "Off: makes H.264, which plays everywhere"))),
 ("HDR videos that look pale",
  "<p>Recent iPhones film in HDR, with extra bright highlights. On a screen without HDR, such a video can look grey and washed out. For videos you plan to share widely, switch HDR off before you film: Settings, Camera, Record Video, HDR Video.</p>"),
 ("From iPhone to PC without conversion",
  "<p>If you copy videos by cable, look at Settings, Apps, Photos on the iPhone. Under Transfer to Mac or PC, Automatic lets the phone convert while copying, and Keep Originals sends the HEVC file as it is.</p>")],

"webm-to-mp4": [
 ("Where WebM files come from",
  "<p>You rarely choose WebM on purpose. It arrives from browser screen recorders, online meeting tools, and stickers or clips saved from a web page. Then an editor or an iPhone refuses it.</p>"),
 ("Expect this one to take longer",
  "<p>WebM usually holds VP8 or VP9 video, and most MP4 players want H.264. So the picture has to be compressed again, and Fast mode can't skip that. On a phone, a long recording may take several minutes. Keep the page open and the screen on until it finishes.</p>"),
 ("Keep text sharp in screen recordings",
  "<ul><li>Leave Resolution at Same as original. Shrinking blurs small letters first.</li><li>Choose High. Screen recordings have little movement, so the file stays small anyway.</li><li>If a browser recording has no length shown or can't be skipped through, converting it repairs that too, because the new file gets a proper index.</li></ul>"),
 ("Transparent WebM",
  "<p>Some WebM animations have a see-through background. H.264 has no transparency, so the background becomes solid. Keep the WebM if you need it for a website overlay.</p>")],

"avi-to-mp4": [
 ("What to expect from old AVI files",
  T(("AVI from", "Usually contains", "Result"),
    ("Old digital camera", "MJPEG", "Much smaller MP4"),
    ("Film from the 2000s", "DivX or Xvid", "Similar look, somewhat smaller"),
    ("Video tape captured on a PC", "DV or uncompressed", "A tiny part of the original size"))),
 ("Don't enlarge it",
  "<p>An AVI from 2005 may be only 640 × 480. Choosing 1080p can't bring back detail that was never recorded. It just makes a bigger, softer file. Leave Resolution at Same as original and choose High.</p>"),
 ("Family tapes: keep the original",
  "<p>If the AVI came from a video tape, it is your master copy. Convert it to MP4 for watching and sharing, and store the AVI on a separate drive. The tape itself gets worse every year, so the file may soon be the best copy that exists.</p>"),
 ("If the picture has stripes",
  "<p>Old camcorders recorded in half-pictures, which show as thin horizontal lines when something moves. That is part of the recording. It is hard to see on a phone and clearer on a big screen.</p>")],

"video-compressor": [
 ("What each setting really does",
  T(("Change", "Effect on size", "What you notice"),
    ("Cut the length in half", "Half", "Nothing"),
    ("4K to 1080p", "Very large drop", "Little, on a phone or laptop"),
    ("1080p to 720p", "Large drop", "Slightly softer on a TV"),
    ("High to Small file", "Large drop", "Blur in fast movement and dark scenes"))
  + "<p>Work from the top down. Use the quality setting last.</p>"),
 ("Why the result can't be predicted exactly",
  "<p>The converter aims for equal quality in every scene, not for a fixed size. A person talking in front of a wall may shrink to a tenth. Trees in the wind or a football match shrink much less. So test with a short piece: set an end time of 20 seconds, look at the size, and multiply.</p>"),
 ("If it got bigger",
  "<p>That happens when the video was already strongly compressed, for example one that came through WhatsApp. There is nothing left to squeeze. Lower the resolution or cut it shorter.</p>"
  "<p>To work out sizes yourself, see <a href=\"" + GUIDE + "video-file-size-calculator\">the simple sum behind every file size</a>.</p>")],

"compress-video-for-whatsapp": [
 ("The limits today",
  "<p>WhatsApp's help pages say a normal video message can be up to 100 MB on a fast connection and 64 MB on a slow one. A file sent as a document can be up to 2 GB. These numbers have changed before.</p>"),
 ("What to choose for your video",
  T(("Length", "Resolution", "Quality"),
    ("Under 2 minutes", "720p", "Medium"),
    ("2 to 8 minutes", "480p", "Medium"),
    ("8 to 20 minutes", "480p", "Small file"),
    ("Longer", "360p, or cut it into parts", "Small file"))
  + "<p>These are starting points. Look at the size under the finished file before you send it.</p>"),
 ("Why not let WhatsApp do it?",
  "<p>WhatsApp shrinks every normal video anyway. If you hand it a huge 4K file, it does so in a hurry, and faces turn blocky. A file that is already small gets changed far less. You also see the result before the other person does.</p>"),
 ("For Status",
  "<p>Status plays only a short piece at a time. Use the start and end times to cut the best part yourself, or WhatsApp will cut it wherever the time runs out.</p>"
  "<p>More in our guide: <a href=\"" + GUIDE + "send-large-video-on-whatsapp\">how to send a large video on WhatsApp</a>.</p>")],

"compress-video-for-email": [
 ("Why 25 MB is really 18 MB",
  "<p>Email was built for text. An attached file is rewritten as letters and numbers for the journey, and that makes it about a third larger. A 24 MB video becomes roughly 32 MB on the way and bounces, although the limit says 25. Aim for 18 MB or less.</p>"),
 ("How long can the video be?",
  T(("Resolution", "Rough bitrate", "Length that fits in 18 MB"),
    ("360p", "0.6 Mbps", "4 minutes"),
    ("480p", "1 Mbps", "2 minutes 20 seconds"),
    ("720p", "2.5 Mbps", "just under 1 minute"))),
 ("When a link is better",
  "<p>Gmail offers to send anything bigger through Google Drive, and Outlook does the same with OneDrive. The person then opens a link. Check the sharing setting first: if it says Restricted, they will only see a request for access.</p>"),
 ("Sending to an office?",
  "<p>Many companies set a lower limit than the public services, and some block video files completely. If your message disappears without an answer, ask by phone how they would like to receive it.</p>")],

"hevc-to-mp4": [
 ("Do you need to convert?",
  T(("Device", "HEVC playback"),
    ("iPhone and iPad with iOS 11 or later, recent Macs", "Yes"),
    ("Android phones from the last few years", "Mostly"),
    ("Windows 10 and 11", "Often needs an extension from the Microsoft Store"),
    ("TVs sold as 4K", "Usually"),
    ("Older Full HD TVs, projectors, car screens", "Usually not"))),
 ("Leave Fast mode off here",
  "<p>This page switches Fast mode off for you. With it on, the HEVC video would only be moved into another box, and it would still not play. Compressing it again as H.264 is the whole point, and it takes time: a 4K clip on a phone can need several minutes for each minute of video.</p>"),
 ("The result may be larger",
  "<p>H.264 needs more data than HEVC for the same picture. If size matters, choose Medium and go down from 4K to 1080p. On a laptop screen the difference is hard to see.</p>"),
 ("Keep the HEVC file",
  "<p>It is the better copy. Devices will handle it more and more easily in the coming years, and detail lost now can't be brought back.</p>")],

"iphone-video-to-mp4": [
 ("Pick settings by who will watch it",
  T(("For", "Resolution", "Quality"),
    ("A colleague's Windows PC", "1080p", "Medium"),
    ("A family group chat", "720p", "Small file"),
    ("A video editor", "Same as original", "High"),
    ("An old TV", "1080p", "High"))),
 ("Videos that are still in iCloud",
  "<p>With Optimise iPhone Storage switched on, the phone keeps only a small copy and downloads the real video when you choose it. If nothing seems to happen after you pick a long video, it is probably still downloading. Open it in Photos first and let it play to the end.</p>"),
 ("Slow motion",
  "<p>The slow part of a slow-motion clip is an instruction in the Photos app and not part of the video file. After conversion it may run at normal speed. To keep the effect, open the clip in Photos, choose Edit and save it, or share it as a new video, and convert that.</p>"),
 ("Record in H.264 from the start",
  "<p>If you send videos to Windows users every week, change one setting instead: Settings, Camera, Formats, Most Compatible. Files get bigger, and the highest 4K frame rates are not available in that mode.</p>")],

"whatsapp-video-not-supported": [
 ("Find the reason in ten seconds",
  T(("What you see", "Reason", "Fix"),
    ("\"Format not supported\" when choosing the video", "MKV, AVI, WMV or HEVC", "Convert on this page"),
    ("It sends, but the other person gets no picture", "HEVC on an older phone", "Convert with Fast mode off"),
    ("\"File too large\"", "Size, not format", "<a href=\"{{root}}compress-video-for-whatsapp/\">Compress it</a>"),
    ("Stuck on sending", "Connection, or a full phone", "Change to Wi-Fi and free some space"))),
 ("Videos received from someone else",
  "<p>A forwarded video that won't open may simply be incomplete. If it is much smaller than you expect, or stops at the same second each time, ask for it again. Converting can't restore the missing part.</p>"),
 ("Renaming doesn't help",
  "<p>Changing <b>.mkv</b> to <b>.mp4</b> in the file name changes only the label. WhatsApp reads the contents, so it refuses the file in the same way.</p>"),
 ("Need the exact original to arrive?",
  "<p>Send it as a document. WhatsApp then doesn't check or change the video. The person who gets it needs a player such as VLC to open unusual formats.</p>")],

"video-not-playing-on-tv": [
 ("Test one file before you convert twenty",
  "<p>TVs differ, even within one brand. Convert a single short video, copy it to the stick, and play it. If it works, do the others with the same settings.</p>"),
 ("Read the symptom",
  T(("On the TV", "Look at"),
    ("The stick isn't found", "The stick: try FAT32 or exFAT, and the other USB port"),
    ("The file isn't in the list", "The file type: convert to MP4"),
    ("Sound but a black screen", "The video codec: convert with Fast mode off"),
    ("Picture but no sound", "DTS or Dolby sound: convert, the sound becomes AAC"),
    ("It stops and starts", "Too much data: choose 1080p and Medium"))),
 ("Large films and FAT32",
  "<p>A stick formatted as FAT32 can't hold a file above 4 GB. Choose Medium or 720p to stay under it, or format the stick as exFAT. Formatting erases everything on it, so copy your files away first.</p>"
  "<p>Our guide <a href=\"" + GUIDE + "usb-video-not-playing-on-tv\">why your TV won't play a video from a USB stick</a> goes through each step.</p>")],

"no-sound-in-video": [
 ("First, is there any sound in the file?",
  "<p>Play the video in VLC on a computer. VLC can decode nearly every sound format. If you hear sound there and nowhere else, the format is the problem and this page can fix it. If VLC is silent as well, the file has no sound track or an empty one.</p>"),
 ("Sound formats and where they fail",
  T(("Sound inside", "Typical source", "Often silent on"),
    ("AC-3, E-AC-3 (Dolby)", "TV recordings, films", "Browsers, many phones"),
    ("DTS", "Blu-ray copies", "Phones and many TVs"),
    ("PCM", "Cameras", "Some phones and web apps"),
    ("AAC", "Phones, websites", "Hardly anywhere"))),
 ("Voices too quiet after converting?",
  "<p>Films in 5.1 sound keep speech in the centre speaker. On a phone or a laptop with two small speakers, music and effects can cover it. Headphones help, and so does a player with a night mode or a volume boost.</p>"),
 ("Easy things to rule out",
  "<ul><li>The phone's silent switch, or media volume at zero.</li><li>Bluetooth headphones still connected in another room.</li><li>A muted speaker sign on the video in the browser.</li></ul>")],

"video-to-gif": [
 ("Keep it short",
  "<p>A GIF stores whole pictures, so it grows very quickly. This maker uses 12 pictures per second. Three seconds is 36 pictures, and ten seconds is 120. For chats, two to four seconds is ideal.</p>"),
 ("Size or beauty?",
  T(("Format", "Colours", "Size", "Works in"),
    ("GIF", "256 per picture", "Large", "Everywhere, also old email apps"),
    ("Animated WebP", "Millions", "Much smaller", "Modern browsers and many chat apps"),
    ("Short MP4", "Millions", "Smallest", "Social media and chats"))
  + "<p>Many apps that show a GIF really play a small video. If the place you post to accepts MP4, it will look better.</p>"),
 ("Clips that make good GIFs",
  "<ul><li>One clear movement, with the camera held still.</li><li>A plain background. Skies and shadows show stripes because of the 256 colours.</li><li>An ending that looks like the beginning, so that the loop doesn't jump.</li></ul>")],

"compress-video-for-discord": [
 ("The limit at the time of writing",
  "<p>Discord's help page lists 20 MB for free accounts, up from 10 MB, and it says that limits are being tested, so yours may differ. Nitro plans allow far more. If Discord refuses a 15 MB file, your account still has the older limit.</p>"),
 ("How long a clip fits?",
  T(("Setting", "In 10 MB", "In 20 MB"),
    ("480p, about 1 Mbps", "80 seconds", "2 minutes 40 seconds"),
    ("720p, about 2.5 Mbps", "32 seconds", "64 seconds"))
  + "<p>Games with fast movement need more data than this, so expect shorter clips.</p>"),
 ("Make a game clip look good",
  "<ul><li>Cut to the moment itself. Ten sharp seconds are better than a blurry minute.</li><li>Record at 1080p and shrink here. Recording at low quality and then compressing gives you both kinds of damage.</li><li>MP4 with H.264 plays inside the chat. MKV files from OBS only appear as a download.</li></ul>")],
}

# The same for translated pages: (language, page). {{home}} is that language's own home.
NOTES_L = {
("pt", "mp4-to-mp3"): [
 ("Qual qualidade escolher?",
  T(("Opção", "Taxa do MP3", "Uma hora", "Boa para"),
    ("Alta", "192 kbps", "86 MB", "Música"),
    ("Média", "128 kbps", "58 MB", "Aulas e podcasts"),
    ("Arquivo pequeno", "96 kbps", "43 MB", "Voz, em celular com pouco espaço"))
  + "<p>Um número maior não cria detalhe que o vídeo nunca teve. Os vídeos de celular costumam ter som de 96 a 192 kbps, então Alta já é suficiente.</p>"),
 ("Quando o MP3 não é a melhor escolha",
  "<p>O som dentro de um MP4 normalmente é AAC. Ao virar MP3, ele é comprimido pela segunda vez. Na voz ninguém percebe. Se você quer uma cópia exata, converta para <a href=\"{{home}}mp4-to-m4a/\">M4A</a> com o Modo rápido ligado: o som original passa para um arquivo novo sem mudar nada. Para editar, prefira <a href=\"{{home}}mp4-to-wav/\">WAV</a>.</p>"),
 ("Só um trecho da aula",
  "<p>De uma gravação de duas horas, você raramente precisa de tudo. Em Mais opções, escreva o início e o fim. Fica pronto antes, porque o resto é pulado.</p>"),
 ("O MP3 ficou mudo?",
  "<p>Muitas gravações de tela e vídeos em câmera lenta não têm som nenhum. Toque o vídeo original com o volume alto. Se ele também estiver mudo, não há som para tirar.</p>")],

("pt", "mkv-to-mp3"): [
 ("Um MKV pode ter vários idiomas",
  "<p>Filmes e séries em MKV muitas vezes trazem duas ou três faixas de som, por exemplo português e inglês. O MP3 é feito com a primeira faixa do arquivo. Se sair o idioma errado, é porque ele vem primeiro. O programa gratuito VLC mostra todas as faixas no menu Áudio.</p>"),
 ("Som de cinema vira estéreo comum?",
  "<p>O som de um MKV costuma ser AC3 ou DTS, com seis canais. O MP3 trabalha com dois. As vozes e a música continuam lá, mas o efeito de som ao redor se perde. Guarde o MKV se você tem um home theater.</p>"),
 ("Quanto espaço o MP3 ocupa",
  T(("Duração", "Alta (192 kbps)", "Média (128 kbps)"),
    ("Um show de 1 hora", "86 MB", "58 MB"),
    ("Um filme de 2 horas", "173 MB", "115 MB"),
    ("Uma música de 4 minutos", "6 MB", "4 MB"))
  + "<p>O vídeo não entra nessa conta. Por isso um MKV de 4 GB pode virar um MP3 de cem megabytes.</p>"),
 ("O arquivo é muito grande para o celular",
  "<p>O navegador precisa abrir o MKV inteiro, mesmo para tirar só o som. Se um filme grande travar o celular, faça a conversão no computador. Se você quer ficar com a imagem também, use <a href=\"{{home}}mkv-to-mp4/\">MKV para MP4</a>.</p>")],

("ru", "mp4-to-mp3"): [
 ("Какое качество выбрать?",
  T(("Вариант", "Битрейт MP3", "Один час", "Для чего"),
    ("Высокое", "192 кбит/с", "86 МБ", "Музыка"),
    ("Среднее", "128 кбит/с", "58 МБ", "Лекции, подкасты"),
    ("Маленький файл", "96 кбит/с", "43 МБ", "Речь, если на телефоне мало места"))
  + "<p>Большее число не добавит деталей, которых в видео не было. В роликах с телефона звук обычно от 96 до 192 кбит/с, поэтому высокого качества достаточно.</p>"),
 ("Когда MP3 не лучший выбор",
  "<p>Внутри MP4 звук чаще всего записан в AAC. При переводе в MP3 он сжимается второй раз. В речи это не слышно. Если нужна точная копия, выберите <a href=\"{{home}}mp4-to-m4a/\">M4A</a> и оставьте включённым «Быстрый режим»: исходный звук переносится в новый файл без изменений. Для монтажа лучше <a href=\"{{home}}mp4-to-wav/\">WAV</a>.</p>"),
 ("Только нужный фрагмент",
  "<p>Из двухчасовой лекции редко нужно всё. Откройте «Дополнительно» и укажите начало и конец. Так получится быстрее, потому что остальное пропускается.</p>"),
 ("MP3 получился без звука?",
  "<p>Во многих записях экрана и замедленных роликах звука нет совсем. Включите исходное видео погромче. Если и там тишина, извлекать нечего.</p>")],

("ru", "flac-to-mp3"): [
 ("Что меняется при переходе с FLAC на MP3",
  "<p>FLAC хранит музыку без потерь, как на компакт-диске. MP3 убирает то, что ухо почти не замечает, и поэтому занимает в несколько раз меньше места. Вернуть убранное нельзя: если сделать из MP3 снова FLAC, файл вырастет, а звук лучше не станет.</p>"),
 ("Сколько места вы сэкономите",
  T(("Файл", "Песня, 4 минуты", "Альбом, 50 минут"),
    ("FLAC, качество компакт-диска", "около 27 МБ", "около 340 МБ"),
    ("MP3, высокое (192 кбит/с)", "6 МБ", "72 МБ"),
    ("MP3, среднее (128 кбит/с)", "4 МБ", "48 МБ"))
  + "<p>Размер FLAC зависит от музыки: тихая запись фортепиано меньше, плотный рок больше.</p>"),
 ("Когда стоит конвертировать",
  "<p>MP3 нужен для старой магнитолы, плеера на флешке или телефона, где мало места. Если устройство открывает FLAC и места хватает, оставьте всё как есть.</p>"),
 ("Не удаляйте оригиналы",
  "<p>Храните FLAC на компьютере или внешнем диске как архив, а MP3 берите с собой. Тогда позже можно сделать новые копии в любом формате без лишней потери качества.</p>")],

("ur", "mkv-to-mp3"): [
 ("ایک MKV میں کئی زبانیں ہو سکتی ہیں",
  "<p>فلموں اور ڈراموں کی MKV فائل میں اکثر دو یا تین آوازیں ہوتی ہیں، مثلاً اردو اور انگریزی۔ MP3 فائل کی پہلی آواز سے بنتی ہے۔ اگر غلط زبان آئے تو اس کا مطلب ہے کہ فائل میں وہی پہلے ہے۔ مفت VLC پلیئر کے Audio مینو میں ساری آوازیں نظر آ جاتی ہیں۔</p>"),
 ("MP3 کتنی جگہ لے گی",
  T(("دورانیہ", "زیادہ (192 kbps)", "درمیانی (128 kbps)"),
    ("4 منٹ کی نعت یا گانا", "6 MB", "4 MB"),
    ("1 گھنٹے کا بیان", "86 MB", "58 MB"),
    ("2 گھنٹے کی فلم", "173 MB", "115 MB"))
  + "<p>بیان، درس یا انٹرویو کے لیے درمیانی کوالٹی کافی ہے۔ موسیقی کے لیے زیادہ چنیں۔</p>"),
 ("صرف ایک حصہ چاہیے؟",
  "<p>مزید آپشنز کھولیں اور شروع اور اختتام کا وقت لکھیں۔ صرف وہی حصہ نکلے گا اور کام بھی جلدی ختم ہو گا۔</p>"),
 ("فون پر بڑی فائل رک جائے تو",
  "<p>صرف آواز نکالنے کے لیے بھی براؤزر کو پوری MKV کھولنی پڑتی ہے۔ اگر بڑی فلم پر فون رک جائے تو یہی کام کمپیوٹر پر کریں۔ تصویر بھی چاہیے تو <a href=\"{{home}}mkv-to-mp4/\">MKV سے MP4</a> استعمال کریں۔</p>")],

("ur", "resize-video"): [
 ("کون سا سائز کہاں کام آتا ہے",
  T(("ریزولوشن", "تصویر کا سائز", "کہاں استعمال کریں"),
    ("4K", "<bdi dir=\"ltr\">3840 × 2160</bdi>", "بڑا ٹی وی، ایڈیٹنگ"),
    ("1080p", "<bdi dir=\"ltr\">1920 × 1080</bdi>", "یوٹیوب، ٹی وی، لیپ ٹاپ"),
    ("720p", "<bdi dir=\"ltr\">1280 × 720</bdi>", "واٹس ایپ، فون، ای میل"),
    ("480p", "<bdi dir=\"ltr\">854 × 480</bdi>", "کمزور انٹرنیٹ، پرانا فون"))
  + "<p>4K میں 1080p سے چار گنا زیادہ نقطے ہوتے ہیں۔ فون کی چھوٹی اسکرین پر یہ فرق مشکل سے نظر آتا ہے، لیکن فائل بہت بڑی ہو جاتی ہے۔</p>"),
 ("ریزولوشن بدلیں یا کوالٹی؟",
  "<p>ریزولوشن تصویر کی لمبائی چوڑائی ہے، اور کوالٹی یہ کہ تصویر کو کتنا دبایا جائے۔ اگر فائل چھوٹی کرنی ہے تو پہلے ریزولوشن ایک درجہ کم کریں اور کوالٹی درمیانی رکھیں۔ 1080p کو بہت زیادہ دبانے سے دھبے نظر آتے ہیں، جبکہ 720p صاف رہتی ہے۔</p>"),
 ("تحریر والی ویڈیو میں احتیاط",
  "<p>اگر ویڈیو میں چھوٹی لکھائی ہے، جیسے کمپیوٹر اسکرین کی ریکارڈنگ یا سبق کی سلائیڈ، تو 720p سے نیچے نہ جائیں، ورنہ لکھائی پڑھی نہیں جائے گی۔</p>"),
 ("اصل فائل سنبھال کر رکھیں",
  "<p>چھوٹی کی گئی ویڈیو کی تفصیل واپس نہیں آتی۔ پہلے نئی فائل چلا کر دیکھ لیں، پھر فیصلہ کریں کہ اصل رکھنی ہے یا نہیں۔ اگر کسی خاص حد تک فائل چھوٹی کرنی ہے تو <a href=\"{{home}}video-compressor/\">ویڈیو کمپریسر</a> بہتر ہے۔</p>")],
}
