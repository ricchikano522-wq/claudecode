import sys, json, wave, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[1], device='cpu', compute_type='int8', cpu_threads=8)
for f in sys.argv[3:]:
    w = wave.open(f); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    segs, info = m.transcribe(a, language='ja', beam_size=1, word_timestamps=True, vad_filter=True)
    out = []
    for s in segs:
        out.append({'s': round(s.start, 2), 'e': round(s.end, 2), 't': s.text, 'w': [[round(w.start, 2), round(w.end, 2), w.word] for w in (s.words or [])]})
    name = f.rsplit('/', 1)[1].replace('.wav', '')
    json.dump(out, open(f'{sys.argv[2]}/{name}.json', 'w'), ensure_ascii=False)
    print(name, len(out), flush=True)
