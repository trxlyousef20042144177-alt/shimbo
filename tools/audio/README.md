# English audio and translations

`assets/say.js` plays `audio/<id>.mp3` and reads meanings from `audio/index.json` (`phrase -> Arabic`, empty when a word has sound only).

After adding or changing a lecture:

1. `node tools/audio/collect.js /tmp/phrases.json` lists every English phrase and word on the pages (needs Playwright).
2. `python tools/audio/record.py missing` prints the new phrases that have no Arabic yet. Put `English<TAB>Arabic` lines in `/tmp/translations.tsv`. Every sentence in an English definition box needs one.
3. `python tools/audio/record.py` updates `audio/index.json` and records only the missing clips. `... say` shows how symbols and abbreviations will be read; add new ones to `SAYAS` or `UP`.

Setup for step 3: `pip install kokoro-onnx lameenc`, plus `kokoro-v1.0.onnx` and `voices-v1.0.bin` from the `model-files-v1.0` release of `thewh1teagle/kokoro-onnx`, in `/tmp/tts` (or set `KOKORO`).

The voice is Kokoro-82M (Apache 2.0), voice `af_heart`, American English.
