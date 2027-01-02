"""
《破界·诸神混战》V18 电影级最终配乐管线 (EXACT2 十轨全分轨精编版)
音源: D:/2026/Suno/Exact_2/ (0 Drums .. 9 Woodwinds, 单曲 123.624s, ~132.06 BPM)
画面: D:/2026/videos_1080p/FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2_MUSIC_V3.mp4 (仅取纯净画面流 -c:v copy)
SFX : D:/2026/videos_1080p/FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01.mp4 (提取原始纯净音效)
产出:
  - D:/2026/Suno/FINAL_2026_AI_BATTLE_BGM_V18_EXACT2.wav / .mp3
  - D:/2026/Suno/FINAL_2026_AI_BATTLE_MIX_V18_EXACT2.wav / .mp3
  - D:/2026/videos_1080p/FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2_EXACT2.mp4
"""
from pathlib import Path
import re
import subprocess as sp
import numpy as np
import scipy.signal as sig
from scipy.ndimage import maximum_filter1d, uniform_filter1d

ROOT = Path(r"D:\2026")
EXACT2_DIR = ROOT / "Suno" / "Exact_2"
SUNO_DIR = ROOT / "Suno"
VIDEO_PIC = ROOT / "videos_1080p" / "FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2_MUSIC_V3.mp4"
VIDEO_SFX = ROOT / "videos_1080p" / "FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01.mp4"
VIDEO_OUT = ROOT / "videos_1080p" / "FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2_EXACT2.mp4"

BD7510 = ROOT / "audio_sources" / "808_audition" / "BD7510.WAV"
TOM22 = ROOT / "audio_sources" / "GitHub" / "big-rusty-drums" / "Samples" / "tom_22" / "center" / "cl" / "t22_vl7_rr1.flac"

S = 48000
DUR = 125.250  # 3,006 frames @ 24fps exact
N = round(DUR * S)
PI = np.pi

STEM_NAMES = [
    "0 Drums", "1 Bass", "2 Guitar", "3 Keyboard", "4 Percussion",
    "5 Strings", "6 Synth", "7 Other", "8 Brass", "9 Woodwinds",
]


def db(val):
    return 10.0 ** (val / 20.0)


def norm(x):
    pk = float(np.max(np.abs(x)))
    return x / pk if pk > 1e-9 else x


def sos_filt(x, cutoff, btype="low", order=2):
    sos = sig.butter(order, cutoff, btype=btype, fs=S, output="sos")
    return sig.sosfilt(sos, x, axis=0)


def biquad_peak(x, f0, q, gain_db):
    A = 10.0 ** (gain_db / 40.0)
    w0 = 2.0 * PI * f0 / S
    alpha = np.sin(w0) / (2.0 * q)
    cosw = np.cos(w0)
    b0 = 1.0 + alpha * A
    b1 = -2.0 * cosw
    b2 = 1.0 - alpha * A
    a0 = 1.0 + alpha / A
    a1 = -2.0 * cosw
    a2 = 1.0 - alpha / A
    sos = np.array([[b0 / a0, b1 / a0, b2 / a0, 1.0, a1 / a0, a2 / a0]], dtype=np.float64)
    return sig.sosfilt(sos, x, axis=0)


def biquad_high_shelf(x, f0, gain_db):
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
    sos = np.array([[b0 / a0, b1 / a0, b2 / a0, 1.0, a1 / a0, a2 / a0]], dtype=np.float64)
    return sig.sosfilt(sos, x, axis=0)


def force_mono_below(x, cutoff=120.0):
    lo = sos_filt(x, cutoff, "low", 4)
    hi = sos_filt(x, cutoff, "high", 4)
    return np.repeat(lo.mean(axis=1, keepdims=True), 2, axis=1) + hi


def load_stereo(path):
    raw = sp.check_output([
        "ffmpeg", "-v", "error", "-i", str(path),
        "-vn", "-ac", "2", "-ar", str(S), "-f", "f32le", "-"
    ])
    return np.frombuffer(raw, dtype="<f4").reshape(-1, 2).astype(np.float64)


def load_mono(path):
    raw = sp.check_output([
        "ffmpeg", "-v", "error", "-i", str(path),
        "-vn", "-ac", "1", "-ar", str(S), "-f", "f32le", "-"
    ])
    return np.frombuffer(raw, dtype="<f4").astype(np.float64)


def ebur128_stats(x):
    p = sp.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ar", str(S), "-ac", "2",
         "-i", "-", "-af", "ebur128=peak=true:framelog=verbose", "-f", "null", "-"],
        input=x.astype("<f4").tobytes(), stderr=sp.PIPE, check=True
    )
    txt = p.stderr.decode(errors="replace").split("Summary:")[-1]
    lufs = float(re.search(r"I:\s+(-?[\d.]+)", txt).group(1))
    lra = float(re.search(r"LRA:\s+(-?[\d.]+)", txt).group(1))
    tp = float(re.search(r"Peak:\s+(-?[\d.]+)", txt).group(1))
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


def master_to_lufs(x, target_lufs=-10.8, ceiling_db=-1.0):
    y = sos_filt(x, 26.0, "high", 3)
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


def atempo_stretch(seg, target_len_samples):
    """Pitch-preserving time stretch via ffmpeg atempo (chained safely for any factor)."""
    src_len = len(seg)
    if src_len < 64 or target_len_samples < 64:
        return np.zeros((target_len_samples, 2), dtype=np.float64)
    rate = src_len / float(target_len_samples)
    if abs(rate - 1.0) < 0.002:
        if src_len >= target_len_samples:
            return seg[:target_len_samples].copy()
        return np.vstack([seg, np.zeros((target_len_samples - src_len, 2))])
    factors = []
    r = rate
    while r < 0.5:
        factors.append(0.5)
        r /= 0.5
    while r > 2.0:
        factors.append(2.0)
        r /= 2.0
    factors.append(r)
    af = ",".join(f"atempo={f:.6f}" for f in factors)
    out_raw = sp.check_output(
        ["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(S), "-ac", "2", "-i", "-",
         "-af", af, "-f", "f32le", "-"],
        input=seg.astype("<f4").tobytes()
    )
    out = np.frombuffer(out_raw, dtype="<f4").reshape(-1, 2).astype(np.float64)
    if len(out) >= target_len_samples:
        return out[:target_len_samples]
    return np.vstack([out, np.zeros((target_len_samples - len(out), 2))])


def apply_kick_sidechain(drums, bass, duck_db=-1.8, attack_ms=4.0, release_ms=65.0):
    """Subtle clean Kick->Bass sidechain so heavy kick and bass punch together cleanly."""
    k_lo = sos_filt(drums.mean(axis=1, keepdims=True), [30.0, 120.0], "band", 4)[:, 0]
    env_abs = np.abs(k_lo)
    # Fast attack, smooth release envelope follower (decimated 10x for speed)
    step = 10
    sub_e = env_abs[::step]
    sr_sub = S / step
    a_att = np.exp(-1.0 / (attack_ms * 1e-3 * sr_sub))
    a_rel = np.exp(-1.0 / (release_ms * 1e-3 * sr_sub))
    follower = np.zeros_like(sub_e)
    cur = 0.0
    for i, val in enumerate(sub_e):
        if val > cur:
            cur = a_att * cur + (1.0 - a_att) * val
        else:
            cur = a_rel * cur + (1.0 - a_rel) * val
        follower[i] = cur
    thr = np.percentile(follower[follower > 1e-4], 72) if np.any(follower > 1e-4) else 0.1
    pk = np.max(follower) + 1e-9
    norm_e = np.clip((follower - thr) / (pk - thr + 1e-9), 0.0, 1.0)
    gain_sub = 10.0 ** ((duck_db * norm_e) / 20.0)
    gain = np.interp(np.arange(len(bass)), np.arange(len(gain_sub)) * step, gain_sub)
    return bass * gain[:, None]


def simple_stereo_reverb_tail(seg, tail_s=1.8):
    """Smooth cinematic stereo reverb decay for finale outro ending (no hard stop)."""
    n_tail = round(tail_s * S)
    padded = np.vstack([seg, np.zeros((n_tail, 2), dtype=np.float64)])
    rng = np.random.default_rng(20270102)
    ir_len = round(1.65 * S)
    t = np.arange(ir_len, dtype=np.float64) / S
    env = np.exp(-t * 2.8) * np.clip(t / 0.025, 0.0, 1.0)
    ir_l = sos_filt(rng.normal(size=(ir_len, 1)) * env[:, None], 4200.0, "low", 2)[:, 0]
    ir_r = sos_filt(rng.normal(size=(ir_len, 1)) * env[:, None], 4200.0, "low", 2)[:, 0]
    ir_l /= np.sqrt(np.sum(ir_l ** 2)) + 1e-9
    ir_r /= np.sqrt(np.sum(ir_r ** 2)) + 1e-9
    wet_l = sig.fftconvolve(padded[:, 0], ir_l, mode="full")[:len(padded)]
    wet_r = sig.fftconvolve(padded[:, 1], ir_r, mode="full")[:len(padded)]
    wet = np.column_stack([wet_l, wet_r])
    return padded + 0.34 * wet


def build_sub_punch(strength=1.0, dur_ms=220.0):
    """Subtle, tight low-end cinema sub-punch layer (42-95 Hz focus, supports Exact_2 drums)."""
    n_out = round(dur_ms * 1e-3 * S)
    t = np.arange(n_out, dtype=np.float64) / S

    def trim_load(path):
        x = load_mono(path)
        hits = np.where(np.abs(x) > 0.03)[0]
        return norm(x[max(0, int(hits[0]) - 12):])

    bd = trim_load(BD7510)
    l_bd = np.zeros(n_out)
    l_bd[:min(len(bd), n_out)] = sos_filt(bd[:min(len(bd), n_out), None], 110.0, "low", 3)[:, 0]

    tom = trim_load(TOM22)
    l_tom = np.zeros(n_out)
    lt = min(len(tom), n_out)
    l_tom[:lt] = sos_filt(sos_filt(tom[:lt, None], 65.0, "high", 2), 185.0, "low", 3)[:, 0]

    f_sw = 42.0 + 52.0 * np.exp(-t / 0.020)
    syn = np.tanh(1.25 * np.sin(np.cumsum(2.0 * PI * f_sw / S))) * np.exp(-t * 11.5)

    y = 0.50 * norm(l_bd) + 0.25 * norm(l_tom) + 0.55 * norm(syn)
    env = np.clip(t / 0.002, 0.0, 1.0) * np.clip((t[-1] - t) / 0.045, 0.0, 1.0) ** 1.5
    return norm(y * env) * strength


def smooth_envelope_db(n_len, keyframes):
    """Linearly interpolate (time_sec, db_val) keyframes across n_len samples."""
    ts = np.array([k[0] for k in keyframes], dtype=np.float64) * S
    vs = np.array([k[1] for k in keyframes], dtype=np.float64)
    idx = np.arange(n_len, dtype=np.float64)
    curve_db = np.interp(idx, ts, vs)
    return (10.0 ** (curve_db / 20.0))[:, None]


def main():
    print("[1/5] Loading all 10 Exact_2 stems (48 kHz float64)...", flush=True)
    raw_stems = {name: load_stereo(EXACT2_DIR / f"{name}.mp3") for name in STEM_NAMES}
    src_len = min(len(v) for v in raw_stems.values())
    for k in raw_stems:
        raw_stems[k] = raw_stems[k][:src_len]
    print(f"  Aligned 10 stems length: {src_len/S:.3f}s ({src_len} samples)", flush=True)

    print("[2/5] Applying stem-level EQ, low-end cleanup & Kick->Bass sidechain...", flush=True)
    stems = {}
    for name, arr in raw_stems.items():
        if name == "0 Drums":
            y = sos_filt(arr, 28.0, "high", 2)
            y = biquad_peak(y, 62.0, 1.2, +2.2)
            y = biquad_peak(y, 3200.0, 1.0, +1.4)
            y = force_mono_below(y, 120.0)
            stems[name] = y
        elif name == "1 Bass":
            y = sos_filt(arr, 30.0, "high", 2)
            y = biquad_peak(y, 58.0, 1.1, +2.8)
            y = force_mono_below(y, 120.0)
            stems[name] = y
        else:
            # 115 Hz 2nd-order HP cleanup so sub-bass belongs 100% to Drums & Bass
            y = sos_filt(arr, 115.0, "high", 2)
            if name in ("5 Strings", "8 Brass"):
                y = biquad_high_shelf(y, 8500.0, +0.6)
            stems[name] = y

    stems["1 Bass"] = apply_kick_sidechain(stems["0 Drums"], stems["1 Bass"], duck_db=-1.8, attack_ms=4.0, release_ms=65.0)

    # Pre-group stems into editable buses so we can automate arrangement layers effortlessly
    # and keep 100% phase-locked sample edits across every stem!
    bus_rhythm = stems["0 Drums"] + stems["1 Bass"]
    bus_guitar = stems["2 Guitar"]
    bus_keys = stems["3 Keyboard"] + stems["4 Percussion"] + stems["7 Other"]
    bus_orch = stems["5 Strings"] + stems["6 Synth"] + stems["8 Brass"] + stems["9 Woodwinds"]
    # Also keep separate Drums & Bass for pure blackout muting control!
    buses = {
        "drums": stems["0 Drums"],
        "bass": stems["1 Bass"],
        "guitar": bus_guitar,
        "keys": bus_keys,
        "orch": bus_orch,
    }

    # ==========================================================================
    # Exact 7-act continuous single-song timeline map
    # Format: (src_start_s, src_end_s, dst_start_s, dst_end_s, label, ov_in_s, ov_out_s)
    # Every cut is placed right at a Kick onset (-12ms pre-roll) with 50ms equal-power xfade.
    # ==========================================================================
    segments = [
        # Act 1: Intro -> F227 Fist White Flash (9.458s) -> F480 Whale (20.000s) -> Easel/Flee (30.920s)
        (0.280,  10.455,   0.000,   9.458, "1a_Intro_to_FirstFist",        0.000, 0.045),
        (10.455, 20.300,   9.458,  20.000, "1b_FirstFist_to_WhaleDrop",    0.045, 0.045),
        (20.300, 22.645,  20.000,  22.350, "1c_Whale_Groove_A",            0.045, 0.055),
        # Skip 2 isomorphic bars: 22.645 -> 26.290 (mix_chroma=0.834, env_corr=0.811)
        (26.290, 35.040,  22.350,  30.920, "1d_Whale_Groove_B_to_Flee",    0.055, 0.050),

        # Act 2: Sleeping Cat Funk Comedy (30.920-33.170) -> Guitar Riser -> F824 Giant Chain Drop (34.333)
        (35.040, 37.250,  30.920,  33.170, "2a_Cat_Funk_Piano_Comedy",     0.050, 0.045),
        (38.340, 39.638,  33.170,  34.333, "2b_Guitar_Riser_to_ChainDrop", 0.045, 0.035),

        # Act 3: Mid Heavy Combat (34.333 -> 64.167) with exact Grok (42.000) & Barrier (50.000) anchors
        (39.638, 47.790,  34.333,  42.000, "3a_ChainDrop_to_GrokSlash",    0.035, 0.055),
        (47.790, 54.690,  42.000,  48.550, "3b_Grok_to_Loop1_Out",         0.055, 0.065),
        # Loop1b isomorphic 4-bar jump: 54.690 -> 47.765 (bass_chroma=0.448, env_corr=0.889)
        (47.765, 49.365,  48.550,  50.000, "3c_Loop1_to_BarrierShatter",   0.065, 0.045),
        (49.365, 54.690,  50.000,  54.930, "3d_Barrier_to_DSBox",          0.045, 0.065),
        # Loop1b second entry: 54.690 -> 47.765 -> natural blackout brake at 57.870
        (47.765, 57.870,  54.930,  64.167, "3e_DSBox_to_BlackoutBrake",    0.065, 0.035),

        # Blackout (17 frames: 64.167 -> 64.875 = 0.708s): natural cliff silence + ripping guitar slide!
        (57.960, 58.790,  64.167,  64.875, "3f_Blackout_Guitar_Whip",      0.035, 0.025),

        # Act 4: Vortex Re-ignition (64.875) -> Gemini Overload -> Q-version charge (85.040)
        (58.935, 63.775,  64.875,  70.050, "4a_Vortex_Reignite_A",         0.025, 0.065),
        # Loop2b isomorphic 2-bar jump: 63.775 -> 60.175 (mix_chroma=0.948, env_corr=0.967!!)
        (60.175, 73.950,  70.050,  85.040, "4b_Vortex_to_ChibiGag",        0.065, 0.055),

        # Act 5: Q-version Audience Comedy (85.040-89.000) -> Claude Captured (89.000-92.540) -> Chase Riser -> F2310 Punch (96.250)
        (73.950, 78.140,  85.040,  89.000, "5a_Chibi_Funk_Piano_Gag",      0.055, 0.045),
        (78.140, 81.560,  89.000,  92.540, "5b_SlapBass_Claude_Capture",   0.045, 0.075),
        # Same-key jump: 81.560 -> 95.725 (mix_chroma=0.831, snare/kick sprint into climax drop!)
        (95.725, 99.648,  92.540,  96.250, "5c_Sprint_Riser_to_GPTPunch",  0.075, 0.035),

        # Act 6: Ultimate Climax (96.250) -> Dive Land (109.750) -> Red Wall 1mm Natural Hard Brake (114.000)
        (99.648, 108.650, 96.250, 105.050, "6a_Climax_Drop_A",             0.035, 0.065),
        # Loop3b isomorphic 2-bar jump: 108.650 -> 104.800 (mix_chroma=0.935, bass_chroma=0.530!)
        (104.800, 113.870, 105.050, 114.000, "6b_Climax_Loop3_to_RedWall", 0.065, 0.025),

        # Act 7: Red Wall Suspension (114.000-116.100) -> Reconcile -> Dawn 9-gather -> Pelicans Finale (125.250)
        (113.870, 116.055, 114.000, 116.100, "7a_RedWall_Guitar_Suspend",  0.025, 0.050),
        (116.055, 119.025, 116.100, 119.350, "7b_Warm_Strings_Reconcile",  0.050, 0.050),
        (119.025, 120.345, 119.350, 120.750, "7c_Pure_Piano_LookBack",     0.050, 0.050),
        (120.345, 122.665, 120.750, 123.400, "7d_Heroic_Dawn_Rise",        0.050, 0.045),
        (122.665, 123.624, 123.400, 124.750, "7e_Final_Slam_Tail",         0.045, 0.000),
    ]

    print("[3/5] Phase-locked rendering of 5 stem buses across 23 exact segments...", flush=True)
    rendered = {k: np.zeros((N, 2), dtype=np.float64) for k in buses}
    preroll_s = 0.012  # align seam 12ms before kick transient for razor-sharp attack

    for s0, s1, d0, d1, label, ov_in, ov_out in segments:
        rate = (s1 - s0) / (d1 - d0)
        # Pad source/dest slightly for seamless equal-power overlap
        pad_l = ov_in * 0.5
        pad_r = ov_out * 0.5
        src_a = max(0, round((s0 - preroll_s - pad_l * rate) * S)) if d0 > 0 else max(0, round(s0 * S))
        src_b = min(src_len, round((s1 - (preroll_s if ov_out > 0 else 0.0) + pad_r * rate) * S))
        dst_a = round((d0 - (pad_l if d0 > 0 else 0.0)) * S)
        dst_b = round((d1 + pad_r) * S)
        target_len = max(64, dst_b - dst_a)

        # Print exact stretch ratio check
        print(f"  {label:30s} | src [{s0:7.3f}->{s1:7.3f}] -> dst [{d0:7.3f}->{d1:7.3f}] | rate={rate:.4f}x", flush=True)

        for bname, barr in buses.items():
            seg = barr[src_a:src_b]
            stretched = atempo_stretch(seg, target_len)
            # Equal-power crossfade windows
            fi = round(ov_in * S) if d0 > 0 and ov_in > 0 else round(0.03 * S)
            fo = round(ov_out * S) if ov_out > 0 else round(0.01 * S)
            if fi > 0 and fi < len(stretched):
                stretched[:fi] *= np.sin(0.5 * PI * np.linspace(0.0, 1.0, fi))[:, None]
            if fo > 0 and fo < len(stretched):
                stretched[-fo:] *= np.sin(0.5 * PI * np.linspace(1.0, 0.0, fo))[:, None]

            ca = max(0, dst_a)
            cb = min(N, dst_a + len(stretched))
            sa = ca - dst_a
            if cb > ca:
                rendered[bname][ca:cb] += stretched[sa:sa + (cb - ca)]

    # Smooth natural reverb tail from 123.00s -> 125.250s so finale breathes cleanly to silence
    tail_src = (
        rendered["drums"][round(123.0 * S):round(124.75 * S)]
        + rendered["bass"][round(123.0 * S):round(124.75 * S)]
        + rendered["guitar"][round(123.0 * S):round(124.75 * S)]
        + rendered["keys"][round(123.0 * S):round(124.75 * S)]
        + rendered["orch"][round(123.0 * S):round(124.75 * S)]
    )
    tail_wet = simple_stereo_reverb_tail(tail_src, tail_s=1.2)
    t_i0 = round(123.0 * S)
    t_len = min(len(tail_wet), N - t_i0)
    # Only add the extra reverb tail smoothly after 123.6s so attack stays punchy
    wet_mask = np.zeros(t_len, dtype=np.float64)
    w_s = round(0.55 * S)
    wet_mask[w_s:] = np.sin(0.5 * PI * np.linspace(0.0, 1.0, min(round(0.4 * S), t_len - w_s))).tolist() + [1.0] * max(0, t_len - w_s - round(0.4 * S))
    fade_out_end = round(1.15 * S)
    end_env = np.ones(t_len, dtype=np.float64)
    end_env[-fade_out_end:] = np.sin(0.5 * PI * np.linspace(1.0, 0.0, fade_out_end)) ** 1.3
    rendered["orch"][t_i0:t_i0 + t_len] += (tail_wet[:t_len] - np.vstack([tail_src, np.zeros((max(0, t_len - len(tail_src)), 2))])[:t_len]) * (wet_mask * end_env)[:, None]

    # ==========================================================================
    # Bus Arrangement Automation (cinema storytelling dynamics!)
    # ==========================================================================
    # 1) Orchestra/Synth arc: restrained (-4 dB) in close-combat Funk (34.3-49.5s),
    #    blossoming (+1.0 dB) from Barrier Shatter (50.0s) through Final Climax!
    orch_env = smooth_envelope_db(N, [
        (0.0,   0.0),
        (33.8,  0.0),
        (34.5, -4.0),
        (49.2, -3.5),
        (50.2, +1.0),
        (64.10, +1.0),
        (64.20, -24.0),  # Blackout mute
        (64.82, -24.0),
        (64.92, +1.0),
        (84.8,  +0.8),
        (85.2,   0.0),
        (95.8,  +0.5),
        (96.3,  +1.2),
        (113.9, +1.2),
        (114.1,  0.0),
        (125.25, 0.0),
    ])
    rendered["orch"] *= orch_env

    # 2) Strict Blackout Mute on Drums & Bass (64.167 -> 64.875s) + gentle comedy dip
    drums_env = smooth_envelope_db(N, [
        (0.0,   0.0),
        (64.12, 0.0),
        (64.18, -60.0),
        (64.84, -60.0),
        (64.88, +0.5),
        (113.95, +0.5),
        (114.08, -18.0),  # Crisp brake at Red Wall!
        (115.95, -18.0),
        (116.15,  0.0),
        (125.25,  0.0),
    ])
    bass_env = smooth_envelope_db(N, [
        (0.0,   +0.3),
        (64.12, +0.3),
        (64.18, -60.0),
        (64.84, -60.0),
        (64.88, +0.8),
        (96.20, +0.8),
        (96.30, +1.2),
        (113.95, +1.0),
        (114.08, -24.0),
        (116.00, -24.0),
        (116.20,  0.0),
        (125.25,  0.0),
    ])
    rendered["drums"] *= drums_env
    rendered["bass"] *= bass_env

    # 3) Deep-space subtle LP air on Guitar slide inside the 17-frame blackout ONLY
    g_raw = rendered["guitar"]
    g_air = sos_filt(g_raw, 3400.0, "low", 2) * db(-1.5)
    b0, b1 = round(64.167 * S), round(64.875 * S)
    ramp = round(0.03 * S)
    g_mix = np.zeros(N, dtype=np.float64)
    g_mix[b0:b1] = 1.0
    g_mix[b0:b0 + ramp] = np.linspace(0.0, 1.0, ramp)
    g_mix[b1 - ramp:b1] = np.linspace(1.0, 0.0, ramp)
    rendered["guitar"] = g_raw * (1.0 - g_mix)[:, None] + g_air * g_mix[:, None]

    # Sum all 5 buses back to single unified soundtrack
    bgm = (
        rendered["drums"]
        + rendered["bass"]
        + rendered["guitar"]
        + rendered["keys"]
        + rendered["orch"]
    )

    # Gentle comedy breathing on sleeping cat & chibi audience gag
    comedy_env = smooth_envelope_db(N, [
        (0.0,   0.0),
        (30.8,  0.0),
        (31.1, -1.8),
        (33.0, -1.8),
        (33.3,  0.0),
        (84.9,  0.0),
        (85.2, -1.5),
        (88.8, -1.5),
        (89.1,  0.0),
        (125.25, 0.0),
    ])
    bgm *= comedy_env

    # Gentle tail fade-out over final 1.2s to silence
    fo_end = round(1.20 * S)
    bgm[-fo_end:] *= (np.sin(0.5 * PI * np.linspace(1.0, 0.0, fo_end)) ** 1.2)[:, None]

    # ==========================================================================
    # Restrained cinema sub-punch layer ONLY on 9 major visual peaks (supports Exact_2!)
    # ==========================================================================
    hit_points = [
        (9.458,   0.78, 220.0, "F227 Intro fist white flash"),
        (20.000,  0.84, 240.0, "F480 DeepSeek whale wave"),
        (34.333,  0.76, 210.0, "F824 Dusk giant chains drop"),
        (42.000,  0.78, 220.0, "F1008 Grok axe slash chain"),
        (50.000,  0.86, 230.0, "F1200 Dual-side barrier break"),
        (64.875,  0.84, 240.0, "F1557 Vortex re-ignition"),
        (96.250,  0.88, 250.0, "F2310 GPT-6.3 starlight punch"),
        (109.750, 0.72, 210.0, "Dive landing slam"),
        (114.000, 1.02, 280.0, "F2736 Red wall 1mm freeze (controlled boom)"),
    ]
    impact_bus = np.zeros((N, 2), dtype=np.float64)
    for t_sec, strength, dur_ms, desc in hit_points:
        hit = build_sub_punch(strength=strength, dur_ms=dur_ms)
        i0 = round(t_sec * S)
        end = min(N, i0 + len(hit))
        if i0 < N:
            impact_bus[i0:end, 0] += hit[:end - i0]
            impact_bus[i0:end, 1] += hit[:end - i0]
        print(f"  Sub-punch accent: {t_sec:7.3f}s | str={strength:.2f} | {desc}", flush=True)

    # Pure BGM Master (-10.8 LUFS, TP <= -1.0 dBTP)
    print("[4/5] Mastering pure BGM EXACT2 (-10.8 LUFS)...", flush=True)
    bgm_master = master_to_lufs(bgm + impact_bus * 0.28, target_lufs=-10.8, ceiling_db=-1.0)

    # Extract CLEAN ORIGINAL SFX from VFX01 (NOT from MUSIC_V3!)
    print("  Extracting clean original SFX from VFX01 (110 Hz HP, -16.5 LUFS, cleaner blackout & outro)...", flush=True)
    sfx_raw = load_stereo(VIDEO_SFX)
    sfx_clean = sfx_raw[:N] if len(sfx_raw) >= N else np.vstack([sfx_raw, np.zeros((N - len(sfx_raw), 2))])
    sfx_clean = sos_filt(sfx_clean, 110.0, "high", 3)

    # Keep blackout (64.17-64.87s) crisp & tense, and gently soften outro SFX so music breathes cleanly
    sfx_trim = smooth_envelope_db(N, [
        (0.0,    0.0),
        (64.12,  0.0),
        (64.20, -7.5),
        (64.82, -7.5),
        (64.92,  0.0),
        (114.10, 0.0),
        (114.40, -3.5),
        (121.80, -3.5),
        (122.40, -5.5),
        (125.25, -6.5),
    ])
    sfx_clean *= sfx_trim

    sfx_mono = np.abs(sfx_clean).max(axis=1)
    sfx_env = uniform_filter1d(sfx_mono, size=round(0.015 * S))
    thr = float(np.percentile(sfx_env, 92))
    excess = np.clip((sfx_env - thr) / (np.max(sfx_env) - thr + 1e-9), 0.0, 1.0)
    duck_lin = (10.0 ** (uniform_filter1d(-2.2 * excess, size=round(0.11 * S)) / 20.0))[:, None]

    sfx_lufs, _, _ = ebur128_stats(sfx_clean)
    sfx_bal = sfx_clean * db(-16.5 - sfx_lufs)
    mix_raw = bgm_master * duck_lin + sfx_bal + impact_bus * 0.28
    mix_raw[:480] *= np.linspace(0.0, 1.0, 480)[:, None]
    mix_raw[-960:] *= np.linspace(1.0, 0.0, 960)[:, None]

    print("  Mastering final BGM+SFX cinema mix EXACT2 (-12.0 LUFS)...", flush=True)
    mix_master = master_to_lufs(mix_raw, target_lufs=-12.0, ceiling_db=-1.0)

    def save_pair(audio, stem):
        w_p = SUNO_DIR / f"{stem}.wav"
        m_p = SUNO_DIR / f"{stem}.mp3"
        data = audio.astype("<f4").tobytes()
        sp.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(S), "-ac", "2",
                "-i", "-", "-c:a", "pcm_s24le", str(w_p)], input=data, check=True)
        sp.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(S), "-ac", "2",
                "-i", "-", "-c:a", "libmp3lame", "-b:a", "320k", str(m_p)], input=data, check=True)
        lufs, lra, tp = ebur128_stats(audio)
        print(f"  EXPORTED {stem}: dur={len(audio)/S:.3f}s | LUFS={lufs:.2f} | LRA={lra:.2f} | TP={tp:.2f} dBTP | max_abs={np.max(np.abs(audio)):.4f}", flush=True)
        return w_p

    save_pair(bgm_master, "FINAL_2026_AI_BATTLE_BGM_V18_EXACT2")
    mix_wav = save_pair(mix_master, "FINAL_2026_AI_BATTLE_MIX_V18_EXACT2")

    print(f"[5/5] Losslessly muxing onto CLEAN_V2 picture stream -> {VIDEO_OUT.name}...", flush=True)
    sp.run([
        "ffmpeg", "-v", "error", "-y",
        "-i", str(VIDEO_PIC),
        "-i", str(mix_wav),
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "320k", "-ar", str(S),
        "-movflags", "+faststart",
        "-shortest",
        str(VIDEO_OUT),
    ], check=True)
    print(f"DONE: {VIDEO_OUT} ({VIDEO_OUT.stat().st_size / 1024 / 1024:.2f} MB)", flush=True)


if __name__ == "__main__":
    main()
