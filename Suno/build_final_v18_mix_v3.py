'''Build FINAL 2026 AI Battle V18 Soundtrack V3:
ZERO mid-song track switches + 100% Flagship Suno V6.1 quality + Micro Beat-Warping
+ Pre-impact 120ms breath duck + 3-layer cinematic combat hit design.

Structure (125.250s / 3,006 frames @ 24fps):
  - First half  (00:00.000 -> 01:04.167): 100% Suno V6.1 Track 04 (beat-warped across 6 visual anchors!)
  - Blackout    (01:04.167 -> 01:04.875): Only track switch in the whole film + reverse sub/air riser
  - Second half (01:04.875 -> 01:54.000): 100% Suno V6.1 Track 03 (beat-warped across 4 visual anchors!)
  - Red wall    (01:54.000 -> 01:56.400): Crisp decay into tense 1mm silence freeze
  - Dawn outro  (01:56.400 -> 02:05.250): Same Track 03 airy intro (5.5 kHz gentle LP, smooth fade)

Muxes losslessly onto FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2.mp4.
'''
from pathlib import Path
import re
import subprocess as sp
import numpy as np
import scipy.signal as sig
from scipy.ndimage import maximum_filter1d, uniform_filter1d

ROOT = Path(r'd:\2026')
SUNO_DIR = ROOT / 'Suno'
VIDEO_IN = ROOT / 'videos_1080p' / 'FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2.mp4'
VIDEO_OUT = ROOT / 'videos_1080p' / 'FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2_MUSIC_V3.mp4'

BD7510 = ROOT / 'audio_sources' / '808_audition' / 'BD7510.WAV'
TOM22 = ROOT / 'audio_sources' / 'GitHub' / 'big-rusty-drums' / 'Samples' / 'tom_22' / 'center' / 'cl' / 't22_vl7_rr1.flac'
SNARE_C = ROOT / 'audio_sources' / 'GitHub' / 'big-rusty-drums' / 'Samples' / 'snare_14' / 'center' / 'top' / 'sn_center_vl10_rr1.flac'

S = 48000
DUR = 125.250  # 3,006 frames @ 24fps exact
N = round(DUR * S)
PI = np.pi
RNG = np.random.default_rng(20270103)


def db(val):
    return 10.0 ** (val / 20.0)


def norm(x):
    pk = float(np.max(np.abs(x)))
    return x / pk if pk > 1e-9 else x


def filt(x, cutoff, btype='low', order=2):
    sos = sig.butter(order, cutoff, btype=btype, fs=S, output='sos')
    return sig.sosfilt(sos, x, axis=0)


def high_shelf(x, f0, gain_db):
    A = 10.0 ** (gain_db / 40.0)
    w0 = 2.0 * PI * f0 / S
    cosw, sinw = np.cos(w0), np.sin(w0)
    sa = 2.0 * np.sqrt(A) * (sinw / 2.0 * np.sqrt(2.0))
    b0 = A * ((A + 1.0) + (A - 1.0) * cosw + sa)
    b1 = -2.0 * A * ((A - 1.0) + (A + 1.0) * cosw)
    b2 = A * ((A + 1.0) + (A - 1.0) * cosw - sa)
    a0 = (A + 1.0) - (A - 1.0) * cosw + sa
    a1 = 2.0 * ((A - 1.0) - (A + 1.0) * cosw)
    a2 = (A + 1.0) - (A - 1.0) * cosw - sa
    return sig.lfilter([b0 / a0, b1 / a0, b2 / a0], [1.0, a1 / a0, a2 / a0], x, axis=0)


def force_mono_below(x, cutoff=120.0):
    lo = filt(x, cutoff, 'low', 4)
    hi = filt(x, cutoff, 'high', 4)
    return np.repeat(lo.mean(axis=1, keepdims=True), 2, axis=1) + hi


def load_stereo(path):
    raw = sp.check_output([
        'ffmpeg', '-v', 'error', '-i', str(path),
        '-vn', '-ac', '2', '-ar', str(S), '-f', 'f32le', '-'
    ])
    return np.frombuffer(raw, dtype='<f4').reshape(-1, 2).astype(np.float64)


def load_mono(path):
    raw = sp.check_output([
        'ffmpeg', '-v', 'error', '-i', str(path),
        '-vn', '-ac', '1', '-ar', str(S), '-f', 'f32le', '-'
    ])
    return np.frombuffer(raw, dtype='<f4').astype(np.float64)


def ebur128_stats(x):
    p = sp.run(
        ['ffmpeg', '-hide_banner', '-nostats', '-f', 'f32le', '-ar', str(S), '-ac', '2',
         '-i', '-', '-af', 'ebur128=peak=true:framelog=verbose', '-f', 'null', '-'],
        input=x.astype('<f4').tobytes(), stderr=sp.PIPE, check=True
    )
    txt = p.stderr.decode(errors='replace').split('Summary:')[-1]
    lufs = float(re.search(r'I:\s+(-?[\d.]+)', txt).group(1))
    lra = float(re.search(r'LRA:\s+(-?[\d.]+)', txt).group(1))
    tp = float(re.search(r'Peak:\s+(-?[\d.]+)', txt).group(1))
    return lufs, lra, tp


def true_peak_limit(x, ceiling_db=-1.0):
    os_f = 4
    ceiling = db(ceiling_db)
    y_up = sig.resample_poly(x, os_f, 1, axis=0)
    pk_up = maximum_filter1d(np.max(np.abs(y_up), axis=1), size=600 * os_f)
    g_up = uniform_filter1d(np.minimum(1.0, (ceiling * 0.985) / (pk_up + 1e-9)), size=260 * os_f)
    y_up = ceiling * np.tanh((y_up * g_up[:, None]) / ceiling)
    y = sig.resample_poly(y_up, 1, os_f, axis=0)[:len(x)]
    return np.clip(y, -ceiling, ceiling)


def master_to_lufs(x, target_lufs=-10.5, ceiling_db=-1.0):
    y = filt(x, 26.0, 'high', 3)
    y = force_mono_below(y, 120.0)
    lufs, _, _ = ebur128_stats(y)
    gain = db(target_lufs - lufs)
    res = y
    for _ in range(7):
        res = true_peak_limit(y * gain, ceiling_db=ceiling_db)
        cur, lra, tp = ebur128_stats(res)
        if abs(cur - target_lufs) < 0.12 and tp <= -0.8:
            break
        gain *= db(target_lufs - cur)
    return res


def normalize_segment_ref(x, ref_start_s, ref_end_s, target_lufs=-12.0):
    seg = x[int(ref_start_s * S):int(ref_end_s * S)]
    lufs, _, _ = ebur128_stats(seg)
    return x * db(target_lufs - lufs)


def atempo_stretch(seg, target_len_samples):
    '''Pitch-preserving time stretch via ffmpeg atempo filter (supports chained factors).'''
    src_len = len(seg)
    if src_len < 64 or target_len_samples < 64:
        return seg
    rate = src_len / float(target_len_samples)
    if abs(rate - 1.0) < 0.002:
        if src_len >= target_len_samples:
            return seg[:target_len_samples].copy()
        return np.vstack([seg, np.zeros((target_len_samples - src_len, 2))])
    # Chain atempo if outside [0.5, 2.0]
    factors = []
    r = rate
    while r < 0.5:
        factors.append(0.5)
        r /= 0.5
    while r > 2.0:
        factors.append(2.0)
        r /= 2.0
    factors.append(r)
    af = ','.join(f'atempo={f:.6f}' for f in factors)
    out_raw = sp.check_output(
        ['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(S), '-ac', '2', '-i', '-',
         '-af', af, '-f', 'f32le', '-'],
        input=seg.astype('<f4').tobytes()
    )
    out = np.frombuffer(out_raw, dtype='<f4').reshape(-1, 2).astype(np.float64)
    if len(out) >= target_len_samples:
        return out[:target_len_samples]
    return np.vstack([out, np.zeros((target_len_samples - len(out), 2))])


def warp_continuous_track(track, anchors, fade_in_s=0.04, fade_out_s=0.055):
    '''Micro beat-warp a single continuous song through (src_sec, dst_sec) anchor pairs.
    Because every adjacent pair shares the exact source waveform & gentle rate (<±12%),
    a 65ms equal-power overlap renders seams completely inaudible!
    '''
    ov_s = 0.065
    dst_start_0 = anchors[0][1]
    dst_end_n = anchors[-1][1]
    out_n = round((dst_end_n - dst_start_0) * S)
    canvas = np.zeros((out_n, 2), dtype=np.float64)

    for k in range(len(anchors) - 1):
        s0, d0 = anchors[k]
        s1, d1 = anchors[k + 1]
        rate = (s1 - s0) / (d1 - d0)
        # Add tiny overlap pad on source & destination edges for seamless intra-song stitch
        pad_l = ov_s * 0.5 if k > 0 else 0.0
        pad_r = ov_s * 0.5 if k < len(anchors) - 2 else 0.0
        src_a = max(0, round((s0 - pad_l * rate) * S))
        src_b = min(len(track), round((s1 + pad_r * rate) * S))
        seg = track[src_a:src_b]

        dst_a = round((d0 - pad_l - dst_start_0) * S)
        dst_b = round((d1 + pad_r - dst_start_0) * S)
        target_len = max(64, dst_b - dst_a)
        stretched = atempo_stretch(seg, target_len)

        fi = round(ov_s * S) if k > 0 else round(fade_in_s * S)
        fo = round(ov_s * S) if k < len(anchors) - 2 else round(fade_out_s * S)
        if fi > 0 and fi < len(stretched):
            stretched[:fi] *= np.sin(0.5 * PI * np.linspace(0.0, 1.0, fi))[:, None]
        if fo > 0 and fo < len(stretched):
            stretched[-fo:] *= np.sin(0.5 * PI * np.linspace(1.0, 0.0, fo))[:, None]

        ca = max(0, dst_a)
        cb = min(out_n, dst_a + len(stretched))
        sa = ca - dst_a
        canvas[ca:cb] += stretched[sa:sa + (cb - ca)]
        print(f'    warp [{s0:6.3f}->{s1:6.3f}s] => video [{d0:6.3f}->{d1:6.3f}s] (rate={rate:.4f}x)', flush=True)

    return canvas


def build_three_layer_hit(strength=1.0, dur_ms=260.0):
    '''3-layer cinematic combat punch:
      1) 45 Hz BD7510 chest sub-bomb
      2) 190 Hz 22" floor-tom armor thud
      3) Tight snare center snap transient (200-4500 Hz)
    '''
    n_out = round(dur_ms * 1e-3 * S)
    t = np.arange(n_out, dtype=np.float64) / S

    def trim_load(path):
        x = load_mono(path)
        hits = np.where(np.abs(x) > 0.03)[0]
        return norm(x[max(0, int(hits[0]) - 12):])

    bd = trim_load(BD7510)
    l_bd = np.zeros(n_out)
    l_bd[:min(len(bd), n_out)] = filt(bd[:min(len(bd), n_out)], 135.0, 'low', 3)

    tom = trim_load(TOM22)
    l_tom = np.zeros(n_out)
    l_tom[:min(len(tom), n_out)] = filt(filt(tom[:min(len(tom), n_out)], 70.0, 'high', 2), 340.0, 'low', 3)

    sn = trim_load(SNARE_C)
    l_sn = np.zeros(n_out)
    ls = min(len(sn), round(0.085 * S), n_out)
    l_sn[:ls] = filt(filt(sn[:ls], 220.0, 'high', 2), 4500.0, 'low', 2) * np.exp(-np.arange(ls) / S * 26.0)

    f_sw = 42.0 + 62.0 * np.exp(-t / 0.022)
    syn = np.tanh(1.38 * np.sin(np.cumsum(2.0 * PI * f_sw / S))) * np.exp(-t * 9.5)

    y = 0.56 * norm(l_bd) + 0.48 * norm(l_tom) + 0.30 * norm(l_sn) + 0.52 * norm(syn)
    env = np.clip(t / 0.0015, 0.0, 1.0) * np.clip((t[-1] - t) / 0.042, 0.0, 1.0) ** 1.4
    return norm(y * env) * strength


def build_blackout_riser(dur_s=0.425):
    n_out = round(dur_s * S)
    t = np.arange(n_out, dtype=np.float64) / S
    u = t / t[-1]
    env = (u ** 2.6) * np.clip((t[-1] - t) / 0.006, 0.0, 1.0)
    sub_r = np.sin(np.cumsum(2.0 * PI * (42.0 + 135.0 * (u ** 2.2)) / S)) * env * 0.72
    air_l = norm(filt(RNG.normal(size=n_out), [450.0, 5200.0], 'bandpass', 2)) * env * 0.56
    air_r = norm(filt(RNG.normal(size=n_out), [680.0, 4800.0], 'bandpass', 2)) * env * 0.56
    return np.column_stack([sub_r + air_l, sub_r + air_r])


def main():
    print('Loading 100% Flagship Suno V6.1 WAV masters (04 + 03 ONLY — 0s V6-MINI)...', flush=True)
    t04 = load_stereo(SUNO_DIR / '04_E_Minor_Charge_13918f3a.wav')[:round(59.80 * S)]
    t03 = load_stereo(SUNO_DIR / '03_E_Minor_Charge_125c62d6.wav')[:round(59.25 * S)]

    # Normalize reference loudness & match subtle upper air so 04 and 03 sound 100% same-session
    t04 = normalize_segment_ref(t04, 20.0, 56.0, -12.0)
    t03 = normalize_segment_ref(t03, 16.0, 50.0, -12.0)
    t04 = high_shelf(t04, 8500.0, +0.9)

    bgm = np.zeros((N, 2), dtype=np.float64)

    # ---- FIRST HALF (00:00.000 -> 01:04.167): 100% continuous V6.1 Track 04 ----
    print('Warping First Half (Track 04 -> 6 visual anchors, ZERO song cuts)...', flush=True)
    anchors_04 = [
        (0.000,  0.000),
        (9.705,  9.458),   # F227 Intro fist white flash
        (19.945, 20.000),  # F480 DeepSeek whale wave explosion
        (32.620, 34.333),  # F824 Dusk giant chain drop
        (39.465, 42.000),  # F1008 Grok axe slash chain
        (46.415, 50.000),  # F1200 Dual-side barrier shatter
        (59.750, 64.167),  # F1540 Blackout frame 1 hard cliff stop
    ]
    half1 = warp_continuous_track(t04, anchors_04, fade_in_s=0.06, fade_out_s=0.055)
    bgm[:len(half1)] += half1

    # ---- ONLY SWITCH POINT: 17-frame natural blackout + reverse sub/air riser ----
    riser = build_blackout_riser(0.425)
    r_i0 = round(64.450 * S)
    bgm[r_i0:r_i0 + len(riser)] += riser * 0.62

    # ---- SECOND HALF (01:04.875 -> 01:54.000): 100% continuous V6.1 Track 03 ----
    print('Warping Second Half (Track 03 -> 4 visual anchors, ZERO song cuts)...', flush=True)
    anchors_03 = [
        (10.155, 64.875),  # F1557 Dark-red vortex re-ignition
        (15.675, 70.500),  # Cat awakening / Terra-Claude battle push
        (29.565, 84.500),  # Chibi DS flex breather transition
        (40.260, 96.250),  # F2310 GPT-6.3 starlight punch white flash
        (59.020, 114.000), # F2736 Red wall 1mm freeze ultimate slam!
    ]
    half2 = warp_continuous_track(t03, anchors_03, fade_in_s=0.025, fade_out_s=0.01)
    h2_i0 = round(64.875 * S)
    h2_end = min(N, h2_i0 + len(half2))
    bgm[h2_i0:h2_end] += half2[:h2_end - h2_i0]

    # Add short controlled post-wall resonance tail (114.000 -> 114.650) then tense silence
    res_src = t03[round(59.020 * S):round(59.250 * S)].copy()
    if len(res_src) > 0:
        res_env = np.linspace(1.0, 0.0, len(res_src)) ** 1.8
        r0 = round(114.000 * S)
        bgm[r0:r0 + len(res_src)] += res_src * res_env[:, None]

    # ---- DAWN OUTRO (01:56.400 -> 02:05.250): Same Track 03 airy intro ----
    outro_len = N - round(116.400 * S)
    outro = filt(t03[round(0.20 * S):round(0.20 * S) + outro_len].copy(), 5500.0, 'low', 2)
    outro = outro[:outro_len] * db(-6.5)
    fi_o = round(1.20 * S)
    fo_o = round(1.85 * S)
    outro[:fi_o] *= np.sin(0.5 * PI * np.linspace(0.0, 1.0, fi_o))[:, None]
    outro[-fo_o:] *= np.sin(0.5 * PI * np.linspace(1.0, 0.0, fo_o))[:, None]
    bgm[round(116.400 * S):] += outro

    # ---- PRE-IMPACT 120ms BREATH DUCK + 10 FRAME-ACCURATE 3-LAYER PUNCHES ----
    hit_points = [
        (4.000,   0.62, 200.0, 'Intro ground slam'),
        (9.458,   0.90, 250.0, 'F227 Intro fist white flash'),
        (20.000,  0.96, 290.0, 'F480 DeepSeek whale wave'),
        (34.333,  0.80, 230.0, 'F824 Dusk giant chains drop'),
        (42.000,  0.92, 260.0, 'F1008 Grok axe slash chain'),
        (46.000,  0.76, 220.0, 'Kimi power chord shatter'),
        (50.000,  0.94, 270.0, 'F1200 Dual-side barrier break'),
        (64.875,  0.98, 290.0, 'F1557 Vortex re-ignition'),
        (96.250,  1.00, 300.0, 'F2310 GPT-6.3 starlight punch'),
        (114.000, 1.18, 350.0, 'F2736 Red wall 1mm freeze (HEAVIEST)'),
    ]

    breath_env = np.ones(N, dtype=np.float64)
    impact_bus = np.zeros((N, 2), dtype=np.float64)
    for t_sec, strength, dur_ms, desc in hit_points:
        # 120ms pre-impact -2.2 dB breath dip releasing dead-on impact frame
        d_start = max(0, round((t_sec - 0.120) * S))
        d_peak = max(0, round((t_sec - 0.012) * S))
        d_end = min(N, round(t_sec * S))
        if d_peak > d_start:
            u = np.linspace(0.0, 1.0, d_peak - d_start)
            dip = 1.0 - (1.0 - db(-2.2)) * (0.5 - 0.5 * np.cos(PI * u))
            breath_env[d_start:d_peak] = np.minimum(breath_env[d_start:d_peak], dip)
        if d_end > d_peak:
            u = np.linspace(0.0, 1.0, d_end - d_peak)
            rel = db(-2.2) + (1.0 - db(-2.2)) * u
            breath_env[d_peak:d_end] = np.minimum(breath_env[d_peak:d_end], rel)

        hit = build_three_layer_hit(strength=strength, dur_ms=dur_ms)
        i0 = round(t_sec * S)
        end = min(N, i0 + len(hit))
        if i0 < N:
            impact_bus[i0:end, 0] += hit[:end - i0]
            impact_bus[i0:end, 1] += hit[:end - i0]
        print(f'  3-layer punch + breath: {t_sec:7.3f}s | {desc}', flush=True)

    bgm *= breath_env[:, None]

    # Subtle gentle comedy dip on sleeping cat (31.6-33.5) and chibi flex (84.8-87.3)
    t_vec = np.arange(N, dtype=np.float64) / S
    scene_db = np.zeros(N, dtype=np.float64)
    for t0, t1, t2, t3, dip_db in [(31.3, 31.8, 33.3, 33.8, -2.5), (84.5, 85.0, 87.1, 87.6, -2.2)]:
        m1 = (t_vec >= t0) & (t_vec < t1)
        m2 = (t_vec >= t1) & (t_vec < t2)
        m3 = (t_vec >= t2) & (t_vec < t3)
        scene_db[m1] = np.minimum(scene_db[m1], dip_db * np.linspace(0.0, 1.0, m1.sum()))
        scene_db[m2] = np.minimum(scene_db[m2], dip_db)
        scene_db[m3] = np.minimum(scene_db[m3], dip_db * np.linspace(1.0, 0.0, m3.sum()))
    bgm *= (10.0 ** (scene_db / 20.0))[:, None]

    # ---- MASTER PURE BGM V3 (-10.5 LUFS) ----
    print('Mastering pure BGM V3...', flush=True)
    bgm_master = master_to_lufs(bgm + impact_bus * 0.34, target_lufs=-10.5, ceiling_db=-1.0)

    # ---- EXTRACT CLEAN_V2 ORIGINAL SFX (85 Hz HP, crisp & slightly lifted to -16.5 LUFS) ----
    print('Extracting original SFX from CLEAN_V2...', flush=True)
    sfx_raw = load_stereo(VIDEO_IN)
    sfx_clean = sfx_raw[:N] if len(sfx_raw) >= N else np.vstack([sfx_raw, np.zeros((N - len(sfx_raw), 2))])
    sfx_clean = filt(sfx_clean, 85.0, 'high', 3)

    sfx_mono = np.abs(sfx_clean).max(axis=1)
    sfx_env = uniform_filter1d(sfx_mono, size=round(0.015 * S))
    thr = float(np.percentile(sfx_env, 92))
    excess = np.clip((sfx_env - thr) / (np.max(sfx_env) - thr + 1e-9), 0.0, 1.0)
    duck_lin = (10.0 ** (uniform_filter1d(-2.5 * excess, size=round(0.11 * S)) / 20.0))[:, None]

    sfx_lufs, _, _ = ebur128_stats(sfx_clean)
    sfx_bal = sfx_clean * db(-16.5 - sfx_lufs)
    mix_raw = bgm_master * duck_lin + sfx_bal + impact_bus * 0.32
    mix_raw[:480] *= np.linspace(0.0, 1.0, 480)[:, None]
    mix_raw[-960:] *= np.linspace(1.0, 0.0, 960)[:, None]

    print('Mastering final BGM+SFX cinema mix V3...', flush=True)
    mix_master = master_to_lufs(mix_raw, target_lufs=-12.0, ceiling_db=-1.0)

    def save_pair(audio, stem):
        w_p = SUNO_DIR / f'{stem}.wav'
        m_p = SUNO_DIR / f'{stem}.mp3'
        data = audio.astype('<f4').tobytes()
        sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(S), '-ac', '2',
                '-i', '-', '-c:a', 'pcm_s24le', str(w_p)], input=data, check=True)
        sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(S), '-ac', '2',
                '-i', '-', '-c:a', 'libmp3lame', '-b:a', '320k', str(m_p)], input=data, check=True)
        lufs, lra, tp = ebur128_stats(audio)
        print(f'EXPORTED {stem}: dur={len(audio)/S:.3f}s | LUFS={lufs:.2f} | LRA={lra:.2f} | TP={tp:.2f} dBTP | max_abs={np.max(np.abs(audio)):.4f}', flush=True)
        return w_p

    save_pair(bgm_master, 'FINAL_2026_AI_BATTLE_BGM_V18_V3')
    mix_wav = save_pair(mix_master, 'FINAL_2026_AI_BATTLE_MIX_V18_V3')

    print(f'Muxing into {VIDEO_OUT.name}...', flush=True)
    sp.run([
        'ffmpeg', '-v', 'error', '-y',
        '-i', str(VIDEO_IN),
        '-i', str(mix_wav),
        '-map', '0:v:0', '-map', '1:a:0',
        '-c:v', 'copy',
        '-c:a', 'aac', '-b:a', '320k', '-ar', str(S),
        '-movflags', '+faststart',
        '-shortest',
        str(VIDEO_OUT)
    ], check=True)
    print(f'MUXED OK: {VIDEO_OUT} ({VIDEO_OUT.stat().st_size / 1024 / 1024:.2f} MB)', flush=True)


if __name__ == '__main__':
    main()
