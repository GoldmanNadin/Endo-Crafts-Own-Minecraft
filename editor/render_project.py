"""Render a project exported from the Endo Craft Editor into the final 1080p video.

usage: python3 render_project.py project.json master_clean.mp4 voice.mp3 out.mp4 [music-file]

master_clean.mp4 is the full-length graded video without subtitles and without audio.
"""
import json, subprocess, sys, wave, os, tempfile
import numpy as np

proj_f, master, voice_f, out_f = sys.argv[1:5]
music_f = sys.argv[5] if len(sys.argv) > 5 else None
P = json.load(open(proj_f))
tmp = tempfile.mkdtemp()
SR = 48000
segs = P['video']
T = sum(s['out'] - s['in'] for s in segs)

def decode(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)

# ---- voice track
v = decode(voice_f)
vt = np.zeros(int(T * SR) + SR, np.float32)
active = np.zeros_like(vt, bool)
fade = int(0.012 * SR)
for t in P['takes']:
    if t.get('mute'): continue
    seg = v[int(t['in'] * SR):int(t['out'] * SR)].copy()
    if len(seg) > 2 * fade:
        seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
    i = int(t['at'] * SR); seg = seg[:max(0, len(vt) - i)]
    vt[i:i + len(seg)] += seg * P.get('voiceVolume', 1.0)
    active[max(0, i - int(0.15 * SR)):i + len(seg) + int(0.1 * SR)] = True
vt = vt[:int(T * SR)]; active = active[:int(T * SR)]

# voice to about -14 LUFS (measured on the voice alone)
def lufs(x):
    p = os.path.join(tmp, 'm.wav'); write(p, x)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float([l for l in r.splitlines() if l.strip().startswith('I:')][-1].split()[1])
def write(p, x, ch=1):
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    w = wave.open(p, 'wb'); w.setnchannels(ch); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
speech = vt[active] if active.any() else vt
g = 10 ** ((-14 - lufs(speech)) / 20); vt *= g

mix = vt.copy()
if music_f:
    m = decode(music_f)
    off = int(P['music'].get('offset', 0) * SR)
    m = np.roll(m, -off) if off else m
    reps = int(np.ceil(len(vt) / len(m)))
    mt = np.tile(m, reps)[:len(vt)]
    m_l = lufs(mt[:min(len(mt), SR * 60)])
    base = 10 ** ((-14 - m_l) / 20) * P['music'].get('volume', 0.35)
    env = np.where(active, 1 - P['music'].get('duck', 0.35), 1.0).astype(np.float32)
    k = int(0.25 * SR); env = np.convolve(env, np.ones(k) / k, 'same')        # smooth ducking
    env[:int(0.6 * SR)] *= np.linspace(0, 1, int(0.6 * SR))
    env[-int(2 * SR):] *= np.linspace(1, 0, int(2 * SR))
    mix = vt + mt * base * env
peak = np.abs(mix).max()
if peak > 0.84: mix *= 0.84 / peak            # about -1.5 dBTP
audio = os.path.join(tmp, 'mix.wav'); write(audio, mix)

# ---- subtitles from takes (same look as the edited video)
def chunks(c):
    L = lambda c: len(' '.join(w[0] for w in c))
    if L(c) <= 38 or len(c) < 3: return [c]
    best = None
    for k in range(1, len(c)):
        a, b = c[:k], c[k:]
        sc = abs(L(a) - L(b)) - (14 if a[-1][0].endswith(',') else 0) + (40 if len(a) < 2 or len(b) < 2 else 0)
        if best is None or sc < best[0]: best = (sc, k)
    return chunks(c[:best[1]]) + chunks(c[best[1]:])
def ts(t):
    h = int(t // 3600); t -= h * 3600; mi = int(t // 60); return f"{h}:{mi:02d}:{t - mi * 60:05.2f}"
ev = []
takes = sorted([t for t in P['takes'] if not t.get('mute') and t['words']], key=lambda t: t['at'])
for ti, t in enumerate(takes):
    nxt = takes[ti + 1]['at'] if ti + 1 < len(takes) else T
    cs = chunks([[w[0], t['at'] + w[1], t['at'] + w[2]] for w in t['words']])
    for ci, c in enumerate(cs):
        start = c[0][1]
        n2 = cs[ci + 1][0][1] if ci + 1 < len(cs) else nxt
        end = max(c[-1][2], min(c[-1][2] + 0.4, n2 - 0.02))
        for j, w in enumerate(c):
            a = start if j == 0 else w[1]; b = c[j + 1][1] if j + 1 < len(c) else end
            if b <= a: continue
            txt = ' '.join(('{\\c&H2EDEF8&}' + x[0] + '{\\c&HFFFFFF&}') if k == j else x[0] for k, x in enumerate(c))
            ev.append(f"Dialogue: 0,{ts(a)},{ts(b)},Sub,,0,0,0,,{'{\\fad(70,0)}' if j == 0 else ''}{txt}")
ass = os.path.join(tmp, 's.ass')
open(ass, 'w').write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Inter Black,66,&H00FFFFFF,&H000000FF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,1,6,3,2,120,120,148,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(ev) + '\n')

# ---- video: cut the master by the project's segments, burn subtitles, add audio
parts = ''.join(f"[0:v]trim={s['in']}:{s['out']},setpts=PTS-STARTPTS[p{i}];" for i, s in enumerate(segs))
fc = parts + ''.join(f'[p{i}]' for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[c];[c]ass={ass}:fontsdir=/usr/share/fonts/opentype/inter,format=yuv420p[v]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', master, '-i', audio, '-filter_complex', fc, '-map', '[v]', '-map', '1:a',
                '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-maxrate', '9M', '-bufsize', '18M', '-pix_fmt', 'yuv420p',
                '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', out_f], check=True)
print('done', out_f, round(T, 2), 's')
