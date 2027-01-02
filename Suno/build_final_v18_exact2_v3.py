"""
《破界·诸神混战》V18 终极恒速精调配乐 (EXACT2 V3)
保留 V2 满分恒速架构，精准实施前半段 4 项电影级微调:
  1. 第一幕 (00:00 -> 01:04.253): 严格 1.0000x 纯原速, 0 刀剪辑, 整体平移 +0.083s (+2帧),
     一次性锁死 9.46 / 10.56 / 17.79 / 20.67 / 23.18 / 34.39 / 42.57 / 51.36 / 57.95-59.02 强拍!
  2. 00:09.38 红白对轰防掉气: 局部放宽 VFX01 原声 SFX 高通至 45Hz 并微提 +3.0dB,
     叠加干脆克制短低频轰击。
  3. 00:32.0 - 00:37.2 情绪换装手术 (0 变速 0 切拍):
     - 睡猫慢镜 (32.00-33.65s): 柔和压低 Brass/Strings/Guitar/Synth (-9dB), Bass (-6dB), Drums (-4dB)
     - 巨链压跪 (35.12-37.21s): Keyboard -11dB + 1100Hz LP, Drums 1600Hz LP,
       按真实和声根音 (VI级 C -> V级 B -> i级 E) 铺入温暖暗黑 C2+G2+C3 低音大提琴/Sub 铺底!
  4. 精准校正 8 处与真动作帧 0ms 重合的低频托举点 (取消误放早半秒的 42.015s)。
后半段 (01:04.865 -> 02:05.250): 100% 维持 V2 原样 (单一恒定 1.0059x, 0 刀剪辑)!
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
VIDEO_OUT = ROOT / "videos_1080p" / "FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2_EXACT2_V3.mp4"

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


def apply_kick_sidechain(drums, bass, duck_db=-1.8, attack_ms=4.0, release_ms=65.0):
    k_lo = sos_filt(drums.mean(axis=1, keepdims=True), [30.0, 120.0], "band", 4)[:, 0]
    env_abs = np.abs(k_lo)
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


def atempo_single_pass(x, rate):
    raw = sp.check_output(
        ["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(S), "-ac", "2", "-i", "-",
         "-af", f"atempo={rate:.6f}", "-f", "f32le", "-"],
        input=x.astype("<f4").tobytes()
    )
    return np.frombuffer(raw, dtype="<f4").reshape(-1, 2).astype(np.float64)


def make_hall_reverb(seg, tail_s=1.8, lp_hz=4000.0, decay_rate=2.4, seed=20270102):
    n_tail = round(tail_s * S)
    padded = np.vstack([seg, np.zeros((n_tail, 2), dtype=np.float64)])
    rng = np.random.default_rng(seed)
    ir_len = round(min(tail_s, 1.9) * S)
    t = np.arange(ir_len, dtype=np.float64) / S
    env = np.exp(-t * decay_rate) * np.clip(t / 0.025, 0.0, 1.0)
    ir_l = sos_filt(rng.normal(size=(ir_len, 1)) * env[:, None], lp_hz, "low", 2)[:, 0]
    ir_r = sos_filt(rng.normal(size=(ir_len, 1)) * env[:, None], lp_hz, "low", 2)[:, 0]
    ir_l /= np.sqrt(np.sum(ir_l ** 2)) + 1e-9
    ir_r /= np.sqrt(np.sum(ir_r ** 2)) + 1e-9
    wet_l = sig.fftconvolve(padded[:, 0], ir_l, mode="full")[:len(padded)]
    wet_r = sig.fftconvolve(padded[:, 1], ir_r, mode="full")[:len(padded)]
    return np.column_stack([wet_l, wet_r])


def build_sub_support(strength=0.45, dur_ms=160.0):
    n_out = round(dur_ms * 1e-3 * S)
    t = np.arange(n_out, dtype=np.float64) / S
    f_sw = 46.0 + 38.0 * np.exp(-t / 0.022)
    y = np.sin(np.cumsum(2.0 * PI * f_sw / S)) * np.exp(-t * 14.0)
    env = np.clip(t / 0.004, 0.0, 1.0) * np.clip((t[-1] - t) / 0.045, 0.0, 1.0) ** 1.4
    return norm(y * env) * strength


def smooth_envelope_db(n_len, keyframes):
    ts = np.array([k[0] for k in keyframes], dtype=np.float64) * S
    vs = np.array([k[1] for k in keyframes], dtype=np.float64)
    idx = np.arange(n_len, dtype=np.float64)
    return (10.0 ** (np.interp(idx, ts, vs) / 20.0))[:, None]


def crossfade_lp_window(arr, t_in0, t_in1, t_out0, t_out1, lp_hz):
    """Apply a smooth low-pass darkening filter ONLY inside [t_in0, t_out1]."""
    wet = sos_filt(arr, lp_hz, "low", 2)
    n_len = len(arr)
    ts = np.array([0.0, t_in0, t_in1, t_out0, t_out1, n_len / S], dtype=np.float64) * S
    vs = np.array([0.0, 0.0, 1.0, 1.0, 0.0, 0.0], dtype=np.float64)
    mix = np.interp(np.arange(n_len, dtype=np.float64), ts, vs)[:, None]
    return arr * (1.0 - mix) + wet * mix


def build_dark_cello_pad(dur_s=2.45):
    """Warm dark cello/sub drone strictly matching the measured VI-degree C harmony:
    C2 (65.41 Hz) + fifth G2 (98.00 Hz) + rich harmonic C3 (130.81 Hz), low-passed @ 420 Hz.
    Smoothly detuned stereo chorus + gentle bow swell so it blends organically into Exact_2!
    """
    n_out = round(dur_s * S)
    t = np.arange(n_out, dtype=np.float64) / S

    def bowed_voice(freq, detune_cents=0.0, vib_hz=4.2, vib_depth=0.0025):
        f_inst = freq * (2.0 ** (detune_cents / 1200.0)) * (1.0 + vib_depth * np.sin(2.0 * PI * vib_hz * t))
        ph = np.cumsum(2.0 * PI * f_inst / S)
        # Warm bowed fundamental + mellow odd/even harmonics (soft tanh saturation)
        sig_v = 0.65 * np.sin(ph) + 0.24 * np.sin(2.0 * ph) + 0.11 * np.sin(3.0 * ph) + 0.05 * np.sin(4.0 * ph)
        return np.tanh(1.15 * sig_v)

    l_ch = (
        0.58 * bowed_voice(65.41, -4.0, 4.1, 0.0022)
        + 0.30 * bowed_voice(98.00, +3.5, 4.5, 0.0025)
        + 0.22 * bowed_voice(130.81, -6.0, 4.8, 0.0030)
    )
    r_ch = (
        0.58 * bowed_voice(65.41, +4.0, 4.3, 0.0022)
        + 0.30 * bowed_voice(98.00, -3.5, 4.7, 0.0025)
        + 0.22 * bowed_voice(130.81, +6.0, 5.0, 0.0030)
    )
    # Subtle sub-bass weight centered strictly mono (65.41 Hz)
    sub_c = 0.42 * np.sin(2.0 * PI * 65.41 * t)
    pad = np.column_stack([l_ch + sub_c, r_ch + sub_c])
    pad = sos_filt(pad, 420.0, "low", 3)

    # Smooth bow swell envelope: 0.22s attack -> ominous sustain -> 0.45s fade into 37.21s B guitar
    env = np.ones(n_out, dtype=np.float64)
    na = round(0.22 * S)
    nr = round(0.45 * S)
    env[:na] = np.sin(0.5 * PI * np.linspace(0.0, 1.0, na)) ** 1.2
    env[-nr:] = np.sin(0.5 * PI * np.linspace(1.0, 0.0, nr)) ** 1.3
    return norm(pad * env[:, None]) * db(-14.5)


def main():
    print("[1/5] Loading all 10 Exact_2 stems (48 kHz float64)...", flush=True)
    raw = {name: load_stereo(EXACT2_DIR / f"{name}.mp3") for name in STEM_NAMES}
    src_len = min(len(v) for v in raw.values())
    for k in raw:
        raw[k] = raw[k][:src_len]
    print(f"  Aligned 10 stems length: {src_len/S:.3f}s", flush=True)

    print("[2/5] Applying stem-level EQ, 115Hz low-end cleanup & Kick->Bass sidechain...", flush=True)
    stems = {}
    for name, arr in raw.items():
        if name == "0 Drums":
            y = sos_filt(arr, 28.0, "high", 2)
            y = biquad_peak(y, 62.0, 1.2, +2.4)
            y = biquad_peak(y, 3200.0, 1.0, +1.3)
            stems[name] = force_mono_below(y, 120.0)
        elif name == "1 Bass":
            y = sos_filt(arr, 30.0, "high", 2)
            y = biquad_peak(y, 58.0, 1.1, +3.0)
            stems[name] = force_mono_below(y, 120.0)
        else:
            y = sos_filt(arr, 115.0, "high", 2)
            if name in ("5 Strings", "8 Brass"):
                y = biquad_high_shelf(y, 8500.0, +0.5)
            stems[name] = y

    stems["1 Bass"] = apply_kick_sidechain(stems["0 Drums"], stems["1 Bass"], duck_db=-1.8, attack_ms=4.0, release_ms=65.0)

    print("[3/5] Building V3 Act 1 (1.0000x PURE + +0.083s shift + 32-37.2s mood reshape) & Act 2 (1.0059x V2 exact)...", flush=True)
    bgm = np.zeros((N, 2), dtype=np.float64)

    # ---- ACT 1 SHIFT: +0.083s (+2 frames exact @ 24fps) ----
    # Note: stem automation keyframes are written in VIDEO (dst) seconds, so subtract shift when applying to src!
    shift1 = 0.083
    a1_src_n = round(64.170 * S)  # dst spans [0.083 -> 64.253s]

    def env_v(kfs):
        return smooth_envelope_db(a1_src_n, [(max(0.0, t - shift1), g) if idx > 0 and idx < len(kfs) - 1 else (t, g) for idx, (t, g) in enumerate(kfs)])

    # A) Sleeping cat (dst 32.00-33.65s) + giant chain wake swell (33.70-34.35s)
    #    & B) Chain crushing white dragon girl (dst 35.12-37.21s): kill bouncy piano!
    d_a1 = stems["0 Drums"][:a1_src_n] * env_v([
        (0.0, 0.0), (31.82, 0.0), (32.08, -4.0), (33.60, -4.0), (34.25, 0.0), (a1_src_n / S, 0.0)
    ])
    # Darken drums @ 1600 Hz during 35.12-37.21s so upbeat hats vanish & ominous heartbeat kicks stay
    d_a1 = crossfade_lp_window(d_a1, 34.95 - shift1, 35.15 - shift1, 37.05 - shift1, 37.28 - shift1, 1600.0)

    b_a1 = stems["1 Bass"][:a1_src_n] * env_v([
        (0.0, 0.0), (31.82, 0.0), (32.08, -6.0), (33.60, -6.0), (34.25, 0.0), (a1_src_n / S, 0.0)
    ])

    k_a1 = stems["3 Keyboard"][:a1_src_n] * env_v([
        (0.0, 0.0),
        (34.92, 0.0), (35.14, -11.0), (37.06, -11.0), (37.30, 0.0),
        (a1_src_n / S, 0.0)
    ])
    k_a1 = crossfade_lp_window(k_a1, 34.92 - shift1, 35.14 - shift1, 37.06 - shift1, 37.30 - shift1, 1100.0)

    heavy_a1 = (
        stems["2 Guitar"][:a1_src_n]
        + stems["5 Strings"][:a1_src_n]
        + stems["6 Synth"][:a1_src_n]
        + stems["8 Brass"][:a1_src_n]
        + stems["9 Woodwinds"][:a1_src_n]
    ) * env_v([
        (0.0, 0.0), (31.80, 0.0), (32.06, -9.0), (33.62, -9.0), (34.30, 0.0), (a1_src_n / S, 0.0)
    ])

    other_a1 = stems["4 Percussion"][:a1_src_n] + stems["7 Other"][:a1_src_n]

    act1_raw = d_a1 + b_a1 + k_a1 + heavy_a1 + other_a1

    # Smooth 85ms cosine fade-out right after 64.167s (src 64.084s)
    a1_dst0 = round(shift1 * S)
    a1_cut_dst = round(64.167 * S)
    a1_fade = round(0.085 * S)
    a1_end_dst = min(a1_dst0 + a1_src_n, a1_cut_dst + a1_fade)
    a1_use = a1_end_dst - a1_dst0
    act1_seg = act1_raw[:a1_use].copy()
    cut_rel = a1_cut_dst - a1_dst0
    fade_len = min(a1_fade, len(act1_seg) - cut_rel)
    if fade_len > 0:
        act1_seg[cut_rel:cut_rel + fade_len] *= (0.5 + 0.5 * np.cos(PI * np.linspace(0.0, 1.0, fade_len)))[:, None]
    bgm[a1_dst0:a1_dst0 + a1_use] = act1_seg

    # Layer ominous C2+G2+C3 dark cello/sub pad underneath dst 35.02 -> 37.47s (smooth fade into 37.21s B guitar!)
    cello_pad = build_dark_cello_pad(dur_s=2.45)
    cp_i0 = round(35.02 * S)
    bgm[cp_i0:cp_i0 + len(cello_pad)] += cello_pad

    # Ultra-subtle low-passed hall reverb breath gliding through the 17-frame blackout (identical to V2)
    bo_src = act1_raw[max(0, cut_rel - round(0.767 * S)):cut_rel]
    bo_wet = make_hall_reverb(bo_src, tail_s=0.95, lp_hz=1800.0, decay_rate=3.0, seed=101)
    bo_tail = bo_wet[len(bo_src):]
    bo_len = min(round((64.865 - 64.167) * S), len(bo_tail))
    bo_env = np.linspace(1.0, 0.0, bo_len) ** 1.35
    bgm[a1_cut_dst:a1_cut_dst + bo_len] += norm(bo_tail[:bo_len]) * db(-26.0) * bo_env[:, None]

    # ---- ACT 2 (01:04.865 -> end): 100% IDENTICAL TO V2 (1.0059x SINGLE PASS, 0 CUTS!) ----
    full_rhythm = stems["0 Drums"] + stems["1 Bass"]
    full_keys = stems["3 Keyboard"] + stems["4 Percussion"] + stems["7 Other"]
    full_orch_gtr = stems["2 Guitar"] + stems["5 Strings"] + stems["6 Synth"] + stems["8 Brass"] + stems["9 Woodwinds"]

    act2_src_start = round(64.445 * S)
    act2_rate = 1.005900
    act2_orch_env = smooth_envelope_db(
        src_len - act2_src_start,
        [(0.0, 0.0), (20.2, 0.0), (20.5, -2.5), (24.0, -2.5), (24.4, 0.0), ((src_len - act2_src_start) / S, 0.0)]
    )
    act2_src_mix = (
        full_rhythm[act2_src_start:]
        + full_keys[act2_src_start:]
        + full_orch_gtr[act2_src_start:] * act2_orch_env
    )
    act2_stretched = atempo_single_pass(act2_src_mix, act2_rate)
    fi2 = round(0.010 * S)
    act2_stretched[:fi2] *= np.linspace(0.0, 1.0, fi2)[:, None]

    a2_dst = round(64.865 * S)
    a2_fit = min(len(act2_stretched), N - a2_dst)
    bgm[a2_dst:a2_dst + a2_fit] += act2_stretched[:a2_fit]
    a2_end_s = (a2_dst + a2_fit) / S
    print(f"  Act 1: src [0.000->{a1_use/S:.3f}s] -> dst [{shift1:.3f}->{a1_end_dst/S:.3f}s] | rate=1.0000x (+2 frames exact)", flush=True)
    print(f"  Mood reshape: cat duck 32.00-33.65s | dark C2+G2 cello pad 35.02-37.47s + piano -11dB LP1100Hz", flush=True)
    print(f"  Act 2: src [64.445->{src_len/S:.3f}s] -> dst [64.865->{a2_end_s:.3f}s] | rate={act2_rate:.4f}x (V2 EXACT)", flush=True)

    # Warm hall reverb tail on finale slam (identical to V2)
    fin_i0 = round(122.400 * S)
    fin_seg = bgm[fin_i0:a2_dst + a2_fit]
    fin_wet = make_hall_reverb(fin_seg, tail_s=1.90, lp_hz=3800.0, decay_rate=2.2, seed=202)
    fin_tail_only = fin_wet[len(fin_seg) - round(0.40 * S):]
    ft_start = a2_dst + a2_fit - round(0.40 * S)
    ft_len = min(len(fin_tail_only), N - ft_start)
    ft_env = np.concatenate([
        np.linspace(0.0, 1.0, round(0.40 * S)),
        np.ones(max(0, ft_len - round(0.40 * S))),
    ])[:ft_len]
    f_out = min(round(0.95 * S), ft_len)
    ft_env[-f_out:] *= (np.sin(0.5 * PI * np.linspace(1.0, 0.0, f_out)) ** 1.3)
    bgm[ft_start:ft_start + ft_len] += fin_tail_only[:ft_len] * 0.28 * ft_env[:, None]

    last_f = round(0.12 * S)
    bgm[-last_f:] *= np.linspace(1.0, 0.0, last_f)[:, None]

    # ---- 8 PRECISION-ALIGNED SUB-SUPPORT POINTS (EXACT TRUE VISUAL IMPACT FRAMES!) ----
    support_points = [
        (9.375,   0.70, 210.0, "F225 Red-White clash anti-drop short punch"),
        (17.783,  0.46, 165.0, "F427 Dragon lightning vs fan + brass drop"),
        (34.393,  0.52, 175.0, "F825 Dusk giant chains slam"),
        (42.573,  0.52, 175.0, "F1022 Grok axe ACTUALLY hits chain spark!"),
        (51.363,  0.50, 170.0, "F1233 Blue-purple clash white shatter"),
        (64.875,  0.50, 165.0, "F1557 Dark-red vortex restart"),
        (96.265,  0.50, 165.0, "F2310 GPT-6.3 starlight punch"),
        (114.000, 0.56, 170.0, "F2736 Red wall 1mm hard brake"),
    ]
    sub_bus = np.zeros((N, 2), dtype=np.float64)
    for t_sec, strength, dur_ms, desc in support_points:
        hit = build_sub_support(strength=strength, dur_ms=dur_ms)
        i0 = round(t_sec * S)
        end = min(N, i0 + len(hit))
        sub_bus[i0:end, 0] += hit[:end - i0]
        sub_bus[i0:end, 1] += hit[:end - i0]
        print(f"  Sub-support: {t_sec:7.3f}s | str={strength:.2f} | {desc}", flush=True)

    # Pure BGM Master (-10.8 LUFS)
    print("[4/5] Mastering pure BGM EXACT2 V3 (-10.8 LUFS)...", flush=True)
    bgm_master = master_to_lufs(bgm + sub_bus * 0.20, target_lufs=-10.8, ceiling_db=-1.0)

    # Clean Original SFX from VFX01 (NOT from MUSIC_V3!)
    # Special localized 09.25-09.85s: widen HP down to 45 Hz & boost +3.0 dB to keep clash impact massive!
    print("  Extracting clean original SFX from VFX01 (110Hz HP global, 45Hz HP +3dB @ 09.25-09.85s)...", flush=True)
    sfx_raw = load_stereo(VIDEO_SFX)
    sfx_raw = sfx_raw[:N] if len(sfx_raw) >= N else np.vstack([sfx_raw, np.zeros((N - len(sfx_raw), 2))])
    sfx_hi = sos_filt(sfx_raw, 110.0, "high", 3)
    sfx_wide = sos_filt(sfx_raw, 45.0, "high", 3)
    w_ts = np.array([0.0, 9.18, 9.26, 9.82, 9.95, DUR], dtype=np.float64) * S
    w_vs = np.array([0.0, 0.0, 1.0, 1.0, 0.0, 0.0], dtype=np.float64)
    w_mix = np.interp(np.arange(N, dtype=np.float64), w_ts, w_vs)[:, None]
    sfx_clean = sfx_hi * (1.0 - w_mix) + sfx_wide * w_mix

    sfx_trim = smooth_envelope_db(N, [
        (0.0,    0.0),
        (9.18,   0.0),
        (9.26,  +3.0),
        (9.82,  +3.0),
        (9.96,   0.0),
        (64.10,  0.0),
        (64.20, -8.0),
        (64.82, -8.0),
        (64.92,  0.0),
        (114.20, 0.0),
        (114.60, -3.5),
        (125.25, -3.5),
    ])
    sfx_clean *= sfx_trim

    sfx_mono = np.abs(sfx_clean).max(axis=1)
    sfx_env = uniform_filter1d(sfx_mono, size=round(0.015 * S))
    thr = float(np.percentile(sfx_env, 92))
    excess = np.clip((sfx_env - thr) / (np.max(sfx_env) - thr + 1e-9), 0.0, 1.0)
    duck_lin = (10.0 ** (uniform_filter1d(-2.0 * excess, size=round(0.11 * S)) / 20.0))[:, None]

    sfx_lufs, _, _ = ebur128_stats(sfx_clean)
    sfx_bal = sfx_clean * db(-16.8 - sfx_lufs)
    mix_raw = bgm_master * duck_lin + sfx_bal + sub_bus * 0.18
    mix_raw[:480] *= np.linspace(0.0, 1.0, 480)[:, None]
    mix_raw[-960:] *= np.linspace(1.0, 0.0, 960)[:, None]

    print("  Mastering final BGM+SFX cinema mix EXACT2 V3 (-12.0 LUFS)...", flush=True)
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

    save_pair(bgm_master, "FINAL_2026_AI_BATTLE_BGM_V18_EXACT2_V3")
    mix_wav = save_pair(mix_master, "FINAL_2026_AI_BATTLE_MIX_V18_EXACT2_V3")

    print(f"[5/5] Losslessly muxing -> {VIDEO_OUT.name}...", flush=True)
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
