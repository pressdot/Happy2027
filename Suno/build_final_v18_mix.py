'''Build FINAL 2026 AI Battle V18 Soundtrack & Muxed 1080p Master.
Synthesizes the best sections of all 4 Suno E-Minor Charge WAV masters into one seamless,
hard-hitting, frame-accurate 125.250s (3,006 frames @ 24fps) cinematic soundtrack aligned
directly to FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01.mp4.

Zero modification to any source WAV or source MP4.
'''
from pathlib import Path
import re
import subprocess as sp
import numpy as np
import scipy.signal as sig
from scipy.ndimage import maximum_filter1d, uniform_filter1d

ROOT = Path(r'd:\2026')
SUNO_DIR = ROOT / 'Suno'
VIDEO_IN = ROOT / 'videos_1080p' / 'FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01.mp4'
VIDEO_OUT = ROOT / 'videos_1080p' / 'FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_FINAL_MUSIC.mp4'

BD7510 = ROOT / 'audio_sources' / '808_audition' / 'BD7510.WAV'
TOM22 = ROOT / 'audio_sources' / 'GitHub' / 'big-rusty-drums' / 'Samples' / 'tom_22' / 'center' / 'cl' / 't22_vl7_rr1.flac'

S = 48000
DUR = 125.250  # 3,006 frames @ 24fps exactly
N = round(DUR * S)  # 6,012,000 samples
PI = np.pi
RNG = np.random.default_rng(20270102)


def db(val):
    return 10.0 ** (val / 20.0)


def norm(x):
    pk = float(np.max(np.abs(x)))
    return x / pk if pk > 1e-9 else x


def filt(x, cutoff, btype='low', order=2):
    sos = sig.butter(order, cutoff, btype=btype, fs=S, output='sos')
    return sig.sosfilt(sos, x, axis=0)


def peak_eq(x, f0, q, gain_db):
    b, a = sig.iirpeak(f0, q, fs=S)
    return x + (db(gain_db) - 1.0) * sig.lfilter(b, a, x, axis=0)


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


def nearest_zero_crossing(x_stereo, idx, search=480):
    mono = x_stereo.mean(axis=1)
    lo = max(1, idx - search)
    hi = min(len(mono) - 1, idx + search)
    seg = mono[lo:hi]
    signs = np.sign(seg)
    crossings = np.where(np.diff(signs) != 0)[0]
    if len(crossings) == 0:
        return idx
    best = crossings[np.argmin(np.abs((lo + crossings) - idx))]
    return int(lo + best)


def find_beat_snap_offset(track, target_idx, max_shift_s=0.10):
    '''Fine-shift slice start slightly within ±0.10s to lock onto local strong onset/transient.'''
    sh = round(max_shift_s * S)
    lo = max(0, target_idx - sh)
    hi = min(len(track) - 1024, target_idx + sh)
    seg = track[lo:hi].mean(axis=1)
    hop = 240  # 5ms
    m = (len(seg) // hop) * hop
    env = np.sqrt(np.mean(seg[:m].reshape(-1, hop) ** 2, axis=1))
    flux = np.maximum(np.diff(np.log1p(env * 25.0)), 0.0)
    if len(flux) == 0:
        return target_idx
    # Prefer peaks closest to center with high flux
    scores = flux - 0.18 * np.abs(np.arange(len(flux)) - len(flux) / 2.0) / max(1.0, len(flux) / 2.0)
    best_pos = int(np.argmax(scores)) * hop
    return nearest_zero_crossing(track, lo + best_pos, search=240)


def slice_exact(track, start_s, end_s, snap=False):
    i0 = round(start_s * S)
    i1 = round(end_s * S)
    if snap:
        i0_snapped = find_beat_snap_offset(track, i0, max_shift_s=0.09)
        delta = i0_snapped - i0
        i0 = i0_snapped
        i1 = min(len(track), max(i0 + 1, i1 + delta))
    else:
        i0 = nearest_zero_crossing(track, i0, search=300)
        i1 = nearest_zero_crossing(track, i1, search=300)
    return track[i0:i1].copy()


def place_xfade(bus, dst_start_s, clip, fade_in_s=0.0, fade_out_s=0.0, gain=1.0, equal_power=True):
    dst0 = round(dst_start_s * S)
    if dst0 >= N or len(clip) == 0:
        return
    c = clip.copy() * gain
    fi = min(len(c), round(fade_in_s * S))
    fo = min(len(c), round(fade_out_s * S))
    if fi > 0:
        u = np.linspace(0.0, 1.0, fi)
        w = np.sin(0.5 * PI * u) if equal_power else u
        c[:fi] *= w[:, None]
    if fo > 0:
        u = np.linspace(1.0, 0.0, fo)
        w = np.sin(0.5 * PI * u) if equal_power else u
        c[-fo:] *= w[:, None]
    end = min(N, dst0 + len(c))
    if dst0 < 0:
        c = c[-dst0:]
        dst0 = 0
        end = min(N, len(c))
    bus[dst0:end] += c[:end - dst0]


def apply_gain_curve(bus, points):
    '''Smooth piecewise cosine-interpolated gain envelope in dB.
    points: list of (time_sec, db_val) sorted by time.
    '''
    t = np.arange(N, dtype=np.float64) / S
    env_db = np.zeros(N, dtype=np.float64)
    for k in range(len(points) - 1):
        t0, g0 = points[k]
        t1, g1 = points[k + 1]
        if t1 <= t0:
            continue
        mask = (t >= t0) & (t < t1)
        u = (t[mask] - t0) / (t1 - t0)
        # smooth cosine blend
        w = 0.5 - 0.5 * np.cos(PI * u)
        env_db[mask] = g0 + (g1 - g0) * w
    if points:
        env_db[t >= points[-1][0]] = points[-1][1]
    bus *= (10.0 ** (env_db / 20.0))[:, None]


def build_sub_impact(strength=1.0, dur_ms=260.0):
    '''Cinematic chest-punch sub impact from local BD7510 + 22" giant floor tom.'''
    n_out = round(dur_ms * 1e-3 * S)
    t = np.arange(n_out, dtype=np.float64) / S

    bd = load_mono(BD7510)
    hits = np.where(np.abs(bd) > 0.03)[0]
    bd = norm(bd[max(0, int(hits[0]) - 12):])
    bd_seg = np.zeros(n_out, dtype=np.float64)
    ln = min(len(bd), n_out)
    bd_seg[:ln] = filt(bd[:ln], 140.0, 'low', 3)

    tom = load_mono(TOM22)
    hits_t = np.where(np.abs(tom) > 0.03)[0]
    tom = norm(tom[max(0, int(hits_t[0]) - 16):])
    tom_seg = np.zeros(n_out, dtype=np.float64)
    lt = min(len(tom), n_out)
    tom_seg[:lt] = filt(filt(tom[:lt], 38.0, 'high', 2), 280.0, 'low', 3)

    # Tight punch pitch sweep
    f_sw = 42.0 + 58.0 * np.exp(-t / 0.024)
    ph = np.cumsum(2.0 * PI * f_sw / S)
    syn = np.tanh(1.35 * np.sin(ph)) * np.exp(-t * 9.0)

    y = 0.55 * norm(bd_seg) + 0.45 * norm(tom_seg) + 0.55 * norm(syn)
    env = np.clip(t / 0.002, 0.0, 1.0) * np.clip((t[-1] - t) / 0.045, 0.0, 1.0) ** 1.4
    return norm(y * env) * strength


def build_blackout_riser(dur_s=0.425):
    '''Dramatic dark sub + filtered air riser leading out of mid blackout into F1557 vortex.'''
    n_out = round(dur_s * S)
    t = np.arange(n_out, dtype=np.float64) / S
    u = t / t[-1]
    env = (u ** 2.6) * np.clip((t[-1] - t) / 0.006, 0.0, 1.0)
    f_up = 42.0 + 135.0 * (u ** 2.2)
    ph = np.cumsum(2.0 * PI * f_up / S)
    sub_r = np.sin(ph) * env * 0.72
    air_l = norm(filt(RNG.normal(size=n_out), [450.0, 5200.0], 'bandpass', 2)) * env * 0.55
    air_r = norm(filt(RNG.normal(size=n_out), [680.0, 4800.0], 'bandpass', 2)) * env * 0.55
    return np.column_stack([sub_r + air_l, sub_r + air_r])


def main():
    print('Loading 4 Suno WAV masters...', flush=True)
    t01 = load_stereo(SUNO_DIR / '01_E_Minor_Charge_7f0d6b6a.wav')[:round(187.35 * S)]
    t02 = load_stereo(SUNO_DIR / '02_E_Minor_Charge_97614e81.wav')[:round(185.40 * S)]
    t03 = load_stereo(SUNO_DIR / '03_E_Minor_Charge_125c62d6.wav')[:round(59.25 * S)]
    t04 = load_stereo(SUNO_DIR / '04_E_Minor_Charge_13918f3a.wav')[:round(59.80 * S)]

    # Normalize each song's active climax section to -12.0 LUFS for seamless level consistency
    print('Matching loudness & sub-bass weight across all 4 tracks...', flush=True)
    t01 = normalize_segment_ref(t01, 158.0, 182.5, -12.0)
    t02 = normalize_segment_ref(t02, 138.0, 162.0, -12.0)
    t03 = normalize_segment_ref(t03, 40.0, 58.8, -12.0)
    t04 = normalize_segment_ref(t04, 20.0, 56.0, -12.0)

    # Boost 62 Hz sub weight on 01 & 02 so they slam just as hard as 04 & 03
    t01 = peak_eq(t01, 62.0, 0.8, +3.2)
    t02 = peak_eq(t02, 62.0, 0.8, +2.6)

    # Re-verify peak level after EQ and bring all slightly uniform
    bgm = np.zeros((N, 2), dtype=np.float64)

    # ---- SECTION A: 00:00.000 -> 00:56.000 from Track 04 (00:00.25 -> 00:56.25) ----
    # Aligns: 04@9.70 -> 9.45 flash, 04@20.25 -> 20.00 whale wave, 04@42.25 -> 42.00 Grok axe, 04@48.25 -> 48.00 Kimi rock
    seg_a = slice_exact(t04, 0.25, 56.25, snap=False)
    place_xfade(bgm, 0.0, seg_a, fade_in_s=0.08, fade_out_s=0.30, equal_power=True)

    # ---- SECTION B: 00:55.700 -> 01:04.167 from Track 03 (00:50.65 -> 00:59.12) ----
    # Equal-power 300ms crossfade with beat snap; sharp cliff stop right on blackout frame 01:04.167 (F1540)
    seg_b_len = 64.167 - 55.700
    seg_b = slice_exact(t03, 50.65, 50.65 + seg_b_len, snap=True)
    # Trim/pad exact length to end cleanly at 64.167s
    target_b_n = round(seg_b_len * S)
    seg_b = seg_b[:target_b_n]
    place_xfade(bgm, 55.700, seg_b, fade_in_s=0.30, fade_out_s=0.065, equal_power=True)

    # ---- MID BLACKOUT RISER: 01:04.450 -> 01:04.875 (F1557 vortex re-ignition!) ----
    riser = build_blackout_riser(0.425)
    place_xfade(bgm, 64.450, riser, fade_in_s=0.01, fade_out_s=0.008, gain=0.62, equal_power=False)

    # ---- SECTION C: 01:04.875 -> 01:28.500 from Track 02 (138.40 -> 162.025) ----
    # Fast epic anime rock rush: Terra shield -> Cat awakening -> Gemini 4 -> Chibi DS flex
    seg_c_len = 88.500 - 64.875
    seg_c = slice_exact(t02, 138.40, 138.40 + seg_c_len, snap=True)
    target_c_n = round(seg_c_len * S)
    seg_c = seg_c[:target_c_n]
    place_xfade(bgm, 64.875, seg_c, fade_in_s=0.025, fade_out_s=0.30, equal_power=True)

    # ---- SECTION D: 01:28.200 -> 01:57.600 from Track 01 (158.25 -> 187.35) ----
    # EXACT frame lock: 01's 183.75s nuclear climax hit lands dead-on 01:54.000 (F2736 Red Wall 1mm freeze!)
    # 183.75 - 157.95 = 25.80s -> start at 114.000 - 25.800 = 88.200s!
    seg_d_start_src = 157.95
    seg_d_end_src = 187.35
    seg_d = t01[round(seg_d_start_src * S):round(seg_d_end_src * S)].copy()
    # Post-red-wall rapid emotional decay after 114.38s (leave tense silence space for the 1mm freeze!)
    d_t = np.arange(len(seg_d), dtype=np.float64) / S + 88.200
    after_wall = np.where(
        d_t <= 114.35, 1.0,
        np.where(d_t <= 116.20, np.exp(-((d_t - 114.35) / 0.55)), np.exp(-((116.20 - 114.35) / 0.55)) * np.exp(-((d_t - 116.20) / 0.70)))
    )
    seg_d *= after_wall[:, None]
    place_xfade(bgm, 88.200, seg_d, fade_in_s=0.30, fade_out_s=0.35, equal_power=True)

    # ---- SECTION E: 01:56.600 -> 02:05.250 from Track 02 warm strings intro (00:00.20 -> 00:08.85) ----
    # Softly filtered 2027 golden dawn resolution, gentle fade-in & silk fade-out to zero
    seg_e_len = DUR - 116.600
    seg_e = slice_exact(t02, 0.20, 0.20 + seg_e_len, snap=False)
    seg_e = filt(seg_e, 2400.0, 'low', 3)
    target_e_n = N - round(116.600 * S)
    seg_e = seg_e[:target_e_n]
    place_xfade(bgm, 116.600, seg_e, fade_in_s=1.20, fade_out_s=1.80, gain=db(-7.5), equal_power=True)

    # Smooth scene-aware dynamic shaping (sleeping cat breather @ 31.4-33.6, chibi flex dip @ 84.8-87.6)
    apply_gain_curve(bgm, [
        (0.0, 0.0),
        (31.2, 0.0),
        (31.7, -3.0),
        (33.4, -3.0),
        (34.0, 0.0),
        (84.5, 0.0),
        (85.0, -2.5),
        (87.3, -2.5),
        (87.9, 0.0),
        (125.25, 0.0),
    ])

    # ---- 7 FRAME-ACCURATE CINEMATIC SUB IMPACT PUNCHES ----
    impacts = [
        (9.458, 0.86, 250.0, 'F227 Intro fist flash'),
        (20.000, 0.92, 290.0, 'F480 DeepSeek whale wave'),
        (42.000, 0.88, 250.0, 'F1008 Grok axe slash chain'),
        (50.000, 0.90, 270.0, 'F1200 Dual-side barrier shatter'),
        (64.875, 0.95, 290.0, 'F1557 Vortex re-ignition'),
        (96.250, 0.96, 300.0, 'F2310 GPT-6.3 starlight punch'),
        (114.000, 1.15, 340.0, 'F2736 Red wall 1mm freeze (HEAVIEST)'),
    ]
    impact_bus = np.zeros((N, 2), dtype=np.float64)
    for t_sec, strength, dur_ms, desc in impacts:
        hit = build_sub_impact(strength=strength, dur_ms=dur_ms)
        i0 = round(t_sec * S)
        end = min(N, i0 + len(hit))
        if i0 < N:
            impact_bus[i0:end, 0] += hit[:end - i0]
            impact_bus[i0:end, 1] += hit[:end - i0]
        print(f'  Impact locked: {t_sec:7.3f}s | {desc}', flush=True)

    # ---- MASTER PURE BGM (-10.5 LUFS, TP <= -1.0 dBTP) ----
    bgm_with_impacts = bgm + impact_bus * 0.42
    print('Mastering pure BGM...', flush=True)
    bgm_master = master_to_lufs(bgm_with_impacts, target_lufs=-10.5, ceiling_db=-1.0)

    # ---- EXTRACT & CLEAN ORIGINAL VIDEO SFX (highpass 85 Hz) ----
    print('Extracting original V18 VFX01 SFX track...', flush=True)
    sfx_raw = load_stereo(VIDEO_IN)
    if len(sfx_raw) < N:
        sfx_clean = np.vstack([sfx_raw, np.zeros((N - len(sfx_raw), 2))])
    else:
        sfx_clean = sfx_raw[:N]
    sfx_clean = filt(sfx_clean, 85.0, 'high', 3)

    # Auto-ducking envelope triggered by loud SFX collisions (-1.5 to -2.8 dB gentle dip)
    sfx_mono = np.abs(sfx_clean).max(axis=1)
    win = round(0.015 * S)
    sfx_env = uniform_filter1d(sfx_mono, size=win)
    thr = float(np.percentile(sfx_env, 92))
    excess = np.clip((sfx_env - thr) / (np.max(sfx_env) - thr + 1e-9), 0.0, 1.0)
    # Smooth release ~140ms
    duck_db = uniform_filter1d(-2.8 * excess, size=round(0.11 * S))
    duck_lin = (10.0 ** (duck_db / 20.0))[:, None]

    # Blend BGM + original SFX + cinematic sub impacts
    # Normalize SFX slightly relative to BGM so punches/waves/chains cut cleanly through!
    sfx_lufs, _, _ = ebur128_stats(sfx_clean)
    sfx_bal = sfx_clean * db(-17.8 - sfx_lufs)
    mix_raw = bgm_master * duck_lin + sfx_bal + impact_bus * 0.34

    # Clean final 10ms fade-in and 20ms tail guard
    mix_raw[:480] *= np.linspace(0.0, 1.0, 480)[:, None]
    mix_raw[-960:] *= np.linspace(1.0, 0.0, 960)[:, None]

    print('Mastering final BGM+SFX cinema mix...', flush=True)
    mix_master = master_to_lufs(mix_raw, target_lufs=-12.0, ceiling_db=-1.0)

    # ---- EXPORT WAV & MP3 MASTERS ----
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
        return w_p, m_p

    bgm_wav, _ = save_pair(bgm_master, 'FINAL_2026_AI_BATTLE_BGM_V18')
    mix_wav, _ = save_pair(mix_master, 'FINAL_2026_AI_BATTLE_MIX_V18')

    # ---- LOSSLESS VIDEO MUX (keep original 1080p stream untouched!) ----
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
