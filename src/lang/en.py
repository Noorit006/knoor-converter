"""English interface text (page content for English lives in build.py)."""

NAME = "English"
DIR = "ltr"
LOCALE = "en_US"
FONT = ""

UI = {'tag': 'Any video, any format',
 'engine_idle': 'Engine: idle',
 'install': 'Install app',
 'open_conv': 'Open converter',
 'convert_to': 'Convert to',
 'video': 'Video',
 'audio': 'Audio',
 'gif': 'GIF',
 'resolution': 'Resolution',
 'same': 'Same as original',
 'quality': 'Quality',
 'high': 'High',
 'medium': 'Medium',
 'small': 'Small file',
 'more': 'More options',
 'start': 'Start at',
 'end': 'End at',
 'end_ph': 'end',
 'mute': 'Remove sound',
 'fast': 'Fast mode',
 'fast_hint': '(skip re-encoding when the format allows it)',
 'files': 'Files',
 'clear': 'Clear finished',
 'convert': 'Convert',
 'stop': 'Stop',
 'privacy': 'Your files never leave your device. Everything is converted right here, with no upload.',
 'ios_tip': 'To install on iPhone: tap <b>Share</b>, then <b>Add to Home Screen</b>.',
 'choose_aria': 'Choose video or audio files',
 'drop': 'Drop videos here or <u>tap to choose</u>',
 'drop_src': 'Drop your {src} files here or <u>tap to choose</u>',
 'drop_any': 'Drop your files here or <u>tap to choose</u>',
 'drop_sub': 'MP4, MKV, MOV, AVI, WebM, FLV, WMV, 3GP, MPG, TS, audio files and more',
 'questions': 'Questions',
 'more_conv': 'More converters',
 'popular': 'Popular converters',
 'all_conv': 'All converters',
 'all_conv_link': 'All converters &rarr;',
 'how': 'How to convert {src} to {dst}',
 'what_is': 'What is {x}?',
 'steps': ['<b>Choose your file.</b> Tap the box above or drop your {src} file onto it. You can add many files at once.',
           '<b>Check the settings.</b> {dst} is already selected. Change the quality or size if you like.',
           '<b>Press Convert.</b> The file is converted on your device, so even large files never wait for an upload.',
           '<b>Download or share.</b> Save the {dst} file, or share it straight to WhatsApp and other apps on your phone.'],
 'generic_video': 'video',
 'generic_audio': 'audio',
 'f_converter': 'Converter',
 'f_all': 'All converters',
 'f_about': 'About',
 'f_privacy': 'Privacy',
 'f_terms': 'Terms',
 'f_contact': 'Contact',
 'crumb': 'Converter'}

JS = {}

# added 2026-12-13: no-install badges, share-the-tool card
UI.update({
 "b_install": "No download or install",
 "b_signup": "No sign-up",
 "b_mark": "No watermark",
 "b_free": "100% free",
 "share_title": "Did it work? Share K.Noor Converter with a friend who needs it.",
 "share_wa": "Share on WhatsApp",
 "share_copy": "Copy link",
 "share_msg": "Free video converter that works right in your browser:"
})
UI.update({"fix_problem": "Fix a video problem"})
