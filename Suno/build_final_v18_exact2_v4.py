"""
《破界·诸神混战》V18 终极 0 刀纯原速配乐 (EXACT2 V4)
架构升级:
  - 全片 10 条分轨严格 1.000000x 纯原速直通 (0 刀剪辑, 0 次 atempo!), 整体固定后移 shift=+0.105s
  - 彻底修复黑屏突兀 (01:04.167 -> 01:04.875, 17帧): 弃用硬静音切断, 改为 10 分轨「深渊低通潜泳」:
      * 其余 8 轨: 420 Hz 4阶低通 + -7.0 dB 平滑下潜, 破黑屏瞬间全频打开
      * 0 Drums  : 550 Hz 2阶低通 + -3.5 dB, 保留地下心跳底鼓不断拍
      * 1 Bass   : 仅微收 -2.0 dB 维持深渊低频共振, 破黑屏推回 +0.5 dB
      * 原声 SFX : 柔和压低 -4.5 dB 保留丝滑空气感
  - 完整保留 V3 亲眼验证满分的全部精调:
      * 10 分轨 EQ 净空 + Kick->Bass 侧链
      * 00:09.25-00:09.85 红白对轰 SFX 放宽至 45Hz HP +3.0dB
      * 00:32.00-00:33.65 睡猫慢镜轻收 + 00:35.02-00:37.47 巨链压跪暗黑 C2+G2+C3 低音大提琴铺底
      * 01:25.04-01:29.00 Q 版观众席轻收 -2.5dB
      * 8 处与 src+0.105s 真实强拍重合的极克制 Sub-Support
      * 尾声 122.40-125.250s 温暖大厅立体声混响收束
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
VIDEO_OUT = ROOT / "videos_1080p" / "FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2_EXACT2_V4.mp4"

S = 48000
DUR = 125.250  # 3,006 frames @ 24fps exact
N = round(DUR * S)
PI = np.pi
SHIFT = 0.105  # global constant shift across the ENTIRE uncut song!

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


def crossfade_lp_window(arr, t_in0, t_in1, t_out0, t_out1, lp_hz, order=2):
    wet = sos_filt(arr, lp_hz, "low", order)
    n_len = len(arr)
    ts = np.array([0.0, t_in0, t_in1, t_out0, t_out1, n_len / S], dtype=np.float64) * S
    vs = np.array([0.0, 0.0, 1.0, 1.0, 0.0, 0.0], dtype=np.float64)
    mix = np.interp(np.arange(n_len, dtype=np.float64), ts, vs)[:, None]
    return arr * (1.0 - mix) + wet * mix


def build_dark_cello_pad(dur_s=2.45):
    n_out = round(dur_s * S)
    t = np.arange(n_out, dtype=np.float64) / S

    def bowed_voice(freq, detune_cents=0.0, vib_hz=4.2, vib_depth=0.0025):
        f_inst = freq * (2.0 ** (detune_cents / 1200.0)) * (1.0 + vib_depth * np.sin(2.0 * PI * vib_hz * t))
        ph = np.cumsum(2.0 * PI * f_inst / S)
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
    sub_c = 0.42 * np.sin(2.0 * PI * 65.41 * t)
    pad = np.column_stack([l_ch + sub_c, r_ch + sub_c])
    pad = sos_filt(pad, 420.0, "low", 3)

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

    print(f"[3/5] Placing FULL uncut song at 1.000000x pure speed (0 cuts, 0 atempo, shift={SHIFT:+.3f}s)...", flush=True)
    # Place every stem on the full 125.250s canvas FIRST so ALL automation uses exact video timestamps!
    i0 = round(SHIFT * S)
    fit = min(src_len, N - i0)
    canvas = {}
    for name, arr in stems.items():
        c = np.zeros((N, 2), dtype=np.float64)
        c[i0:i0 + fit] = arr[:fit]
        canvas[name] = c

    # ---- Stem-level storytelling automation (exact VIDEO seconds) ----
    # 1) 0 Drums:
    #    - Sleeping cat (32.00-33.65s): -4.0 dB
    #    - Chain crushing dragon girl (35.12-37.21s): 1600 Hz LP (ominous heartbeat kick)
    #    - Blackout Deep Sub-Filter Dip (64.10-64.90s): 550 Hz LP + -3.5 dB (NEVER cuts out!)
    drums = canvas["0 Drums"] * smooth_envelope_db(N, [
        (0.0, 0.0),
        (31.82, 0.0), (32.08, -4.0), (33.60, -4.0), (34.25, 0.0),
        (64.10, 0.0), (64.20, -3.5), (64.82, -3.5), (64.90, 0.0),
        (DUR, 0.0),
    ])
    drums = crossfade_lp_window(drums, 34.95, 35.15, 37.05, 37.28, 1600.0, order=2)
    drums = crossfade_lp_window(drums, 64.10, 64.20, 64.82, 64.90, 550.0, order=2)

    # 2) 1 Bass:
    #    - Sleeping cat (32.00-33.65s): -6.0 dB
    #    - Blackout Deep Sub-Filter Dip: ONLY -2.0 dB (deep abyss resonance holds the groove!), surge to +0.5 dB
    bass = canvas["1 Bass"] * smooth_envelope_db(N, [
        (0.0, 0.0),
        (31.82, 0.0), (32.08, -6.0), (33.60, -6.0), (34.25, 0.0),
        (64.10, 0.0), (64.20, -2.0), (64.82, -2.0), (64.90, +0.5),
        (65.40, 0.0),
        (DUR, 0.0),
    ])

    # 3) 3 Keyboard:
    #    - Chain crushing dragon girl (35.12-37.21s): -11 dB + 1100 Hz LP (kills bouncy piano!)
    #    - Blackout Deep Sub-Filter Dip (64.08-64.90s): 420 Hz 4th-order LP + -7.0 dB
    kbd = canvas["3 Keyboard"] * smooth_envelope_db(N, [
        (0.0, 0.0),
        (34.92, 0.0), (35.14, -11.0), (37.06, -11.0), (37.30, 0.0),
        (64.08, 0.0), (64.20, -7.0), (64.80, -7.0), (64.90, 0.0),
        (DUR, 0.0),
    ])
    kbd = crossfade_lp_window(kbd, 34.92, 35.14, 37.06, 37.30, 1100.0, order=2)
    kbd = crossfade_lp_window(kbd, 64.08, 64.20, 64.80, 64.90, 420.0, order=4)

    # 4) Heavy melody/orch group (Guitar + Strings + Synth + Brass + Woodwinds):
    #    - Sleeping cat (32.00-33.65s): -9.0 dB
    #    - Blackout Deep Sub-Filter Dip (64.08-64.90s): 420 Hz 4th-order LP + -7.0 dB
    #    - Q-version audience gag (85.04-89.00s): -2.5 dB
    heavy = (
        canvas["2 Guitar"] + canvas["5 Strings"] + canvas["6 Synth"]
        + canvas["8 Brass"] + canvas["9 Woodwinds"]
    ) * smooth_envelope_db(N, [
        (0.0, 0.0),
        (31.80, 0.0), (32.06, -9.0), (33.62, -9.0), (34.30, 0.0),
        (64.08, 0.0), (64.20, -7.0), (64.80, -7.0), (64.90, 0.0),
        (84.74, 0.0), (85.04, -2.5), (88.54, -2.5), (88.94, 0.0),
        (DUR, 0.0),
    ])
    heavy = crossfade_lp_window(heavy, 64.08, 64.20, 64.80, 64.90, 420.0, order=4)

    # 5) Percussion & Other:
    #    - Blackout Deep Sub-Filter Dip (64.08-64.90s): 420 Hz 4th-order LP + -7.0 dB
    perc_oth = (canvas["4 Percussion"] + canvas["7 Other"]) * smooth_envelope_db(N, [
        (0.0, 0.0),
        (64.08, 0.0), (64.20, -7.0), (64.80, -7.0), (64.90, 0.0),
        (DUR, 0.0),
    ])
    perc_oth = crossfade_lp_window(perc_oth, 64.08, 64.20, 64.80, 64.90, 420.0, order=4)

    bgm = drums + bass + kbd + heavy + perc_oth

    # Ominous C2+G2+C3 dark cello/sub pad underneath dst 35.02 -> 37.47s (identical to V3)
    cello_pad = build_dark_cello_pad(dur_s=2.45)
    cp_i0 = round(35.02 * S)
    bgm[cp_i0:cp_i0 + len(cello_pad)] += cello_pad

    # Warm hall reverb tail on finale slam (122.40 -> 125.250s, NO slow-motion stretching!)
    song_end_idx = i0 + fit
    fin_i0 = round(122.400 * S)
    fin_seg = bgm[fin_i0:song_end_idx]
    fin_wet = make_hall_reverb(fin_seg, tail_s=1.90, lp_hz=3800.0, decay_rate=2.2, seed=202)
    fin_tail_only = fin_wet[len(fin_seg) - round(0.40 * S):]
    ft_start = song_end_idx - round(0.40 * S)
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

    print(f"  Full song placed: dst [{SHIFT:.3f}->{song_end_idx/S:.3f}s] | rate=1.000000x (0 cuts, 0 atempo!)", flush=True)
    print("  Blackout (64.167-64.875s): Deep Sub-Filter Dip (420Hz LP -7dB mel, 550Hz LP -3.5dB drums, -2dB bass)", flush=True)

    # ---- 8 PRECISION SUB-SUPPORT POINTS LOCKED TO EXACT (src + 0.105s) TRUE BEATS ----
    support_points = [
        (9.375,   0.70, 210.0, "F225 Red-White clash anti-drop short punch"),
        (17.805,  0.46, 165.0, "F427 Dragon lightning vs fan + brass drop"),
        (34.415,  0.52, 175.0, "F825 Dusk giant chains slam"),
        (42.595,  0.52, 175.0, "F1022 Grok axe ACTUALLY hits chain spark!"),
        (51.385,  0.50, 170.0, "F1233 Blue-purple clash white shatter"),
        (64.875,  0.52, 170.0, "F1557 Dark-red vortex filter-open burst!"),
        (96.140,  0.50, 165.0, "F2307 GPT-6.3 starlight punch (exact 96.035+0.105)"),
        (113.975, 0.56, 170.0, "F2735 Red wall 1mm hard brake (exact 113.870+0.105)"),
    ]
    sub_bus = np.zeros((N, 2), dtype=np.float64)
    for t_sec, strength, dur_ms, desc in support_points:
        hit = build_sub_support(strength=strength, dur_ms=dur_ms)
        hi0 = round(t_sec * S)
        end = min(N, hi0 + len(hit))
        sub_bus[hi0:end, 0] += hit[:end - hi0]
        sub_bus[hi0:end, 1] += hit[:end - hi0]
        print(f"  Sub-support: {t_sec:7.3f}s | str={strength:.2f} | {desc}", flush=True)

    # Pure BGM Master (-10.8 LUFS)
    print("[4/5] Mastering pure BGM EXACT2 V4 (-10.8 LUFS)...", flush=True)
    bgm_master = master_to_lufs(bgm + sub_bus * 0.20, target_lufs=-10.8, ceiling_db=-1.0)

    # Clean Original SFX from VFX01 (NOT from MUSIC_V3!)
    print("  Extracting clean original SFX from VFX01 (110Hz HP global, 45Hz +3dB @ 09.25-09.85, -4.5dB blackout)...", flush=True)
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
        (64.08,  0.0),
        (64.18, -4.5),
        (64.82, -4.5),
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

    print("  Mastering final BGM+SFX cinema mix EXACT2 V4 (-12.0 LUFS)...", flush=True)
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

    save_pair(bgm_master, "FINAL_2026_AI_BATTLE_BGM_V18_EXACT2_V4")
    mix_wav = save_pair(mix_master, "FINAL_2026_AI_BATTLE_MIX_V18_EXACT2_V4")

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
