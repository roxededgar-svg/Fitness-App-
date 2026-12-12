# Erzeugt eine leise, originale Hintergrundmusik (Pad + Puls + "Pling" bei jedem Schritt).
# usage: python3 music.py out.wav meta.json
import wave, struct, math, sys, json
out, meta = sys.argv[1], json.load(open(sys.argv[2]))
dur, hits, mood = float(meta['duration']), meta.get('hits', []), meta.get('mood', 'major')
sr = 44100; n = int(sr * dur)
if mood == 'minor':
    chords = [[110,130.81,164.81],[87.31,110,130.81],[98,123.47,146.83],[82.41,103.83,123.47]]
    bells = [440,523.25,587.33,659.25,783.99,880,1046.5]
else:
    chords = [[110,164.81,220,277.18],[98,146.83,196,246.94],[87.31,130.81,174.61,220],[98,146.83,196,246.94]]
    bells = [659.25,739.99,830.61,880,987.77,1108.73,1318.51,1760]
start = hits[0] if hits else 2.5
buf = [0.0] * n
for i in range(n):
    t = i / sr; c = chords[int(t / 3.5) % 4]
    v = sum(math.sin(2 * math.pi * f * t) * 0.05 for f in c) * (0.72 + 0.28 * math.sin(2 * math.pi * 0.4 * t))
    buf[i] = v * min(1, t / 1.5) * min(1, (dur - t) / 1.5)
for k in range(int(dur * 2)):
    t0 = k * 0.5
    if t0 < start or t0 > dur - 1.5: continue
    s = int(t0 * sr)
    for j in range(int(0.18 * sr)):
        tt = j / sr; f = 105 * math.exp(-tt * 18) + 44
        if s + j < n: buf[s + j] += 0.2 * math.sin(2 * math.pi * f * tt) * math.exp(-tt * 16)
for idx, t0 in enumerate(hits):
    s = int(t0 * sr); f = bells[idx % len(bells)]
    for j in range(int(0.9 * sr)):
        tt = j / sr
        if s + j < n: buf[s + j] += 0.15 * (math.sin(2 * math.pi * f * tt) + 0.4 * math.sin(4 * math.pi * f * tt)) * math.exp(-tt * 5)
m = max(abs(x) for x in buf) or 1
w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes(b''.join(struct.pack('<h', int(x / m * 0.85 * 32767)) for x in buf)); w.close()
