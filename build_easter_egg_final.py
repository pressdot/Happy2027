"""
构建《破界·诸神混战》终极含彩蛋 1080p 母带:
  正片 FINALE1080 (3,006f = 125.250s)
  + 纯黑静默停顿 (29f = 1.208s)
  + 原生 1080p 片尾彩蛋 (169f = 7.042s, 含 Exact_2 俏皮 Funk 碎步 + 糊脸急停 + 落水留白 + 单音收官)
总计: 3,204 帧 = 133.500s (02:13.50)

严格规范:
  - 1920x1080 @ 24.0 fps, bt709 / color_range pc / yuvj420p
  - 上下 138px 严格纯黑 2.39:1 宽银幕遮幅 (像素级对齐正片)
  - 48kHz 立体声 float64 精混, scipy.signal.butter(output='sos') 防 NaN
  - 严禁使用 -shortest
"""
from pathlib import Path
import hashlib
import subprocess as sp
import time
import cv2
import numpy as np
from scipy.signal import butter, sosfiltfilt

t0 = time.time()
ROOT = Path(r"D:\2026")
DIR_1080 = ROOT / "videos_1080p"
SUNO = ROOT / "Suno"
EXACT2 = SUNO / "Exact_2"

MAIN_MP4 = DIR_1080 / "FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2_EXACT2_V4_FINALE1080.mp4"
MAIN_WAV = SUNO / "FINAL_2026_AI_BATTLE_MIX_V18_EXACT2_V4.wav"
EGG_MP4 = DIR_1080 / "styleD_v18_egg_easter_egg.mp4"

OUT_WAV = SUNO / "FINAL_2026_AI_BATTLE_MIX_V18_EXACT2_V4_WITH_EGG.wav"
OUT_MP4 = DIR_1080 / "FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2_EXACT2_V4_FINALE1080_EGG.mp4"
PREVIEW_MP4 = Path(r"C:\Users\Press\.gemini\antigravity\brain\067768aa-6c63-4f99-9ad1-5db4e7fa07cd\scratch\egg_final_preview.mp4")

W, H, FPS = 1920, 1080, 24
BAR = 138
SR = 48000
MAIN_FRAMES = 3006
GAP_FRAMES = 29  # 1.2083s
BYTES = W * 1620  # yuvj420p frame size


def load_audio(path: Path, sr: int = SR) -> np.ndarray:
    p = sp.Popen(
        ["ffmpeg", "-v", "error", "-i", str(path), "-ar", str(sr), "-ac", "2", "-f", "f32le", "-"],
        stdout=sp.PIPE,
    )
    raw, _ = p.communicate()
    assert p.returncode == 0, f"ffmpeg decode failed for {path}"
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)


def save_wav(path: Path, audio: np.ndarray, sr: int = SR):
    pcm = np.clip(audio, -0.9999, 0.9999).astype(np.float32)
    p = sp.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "2", "-i", "-",
         "-c:a", "pcm_s24le", str(path)],
        stdin=sp.PIPE,
    )
    p.communicate(input=pcm.tobytes())
    assert p.returncode == 0, f"ffmpeg wav write failed for {path}"


def db(x: float) -> float:
    return 10.0 ** (x / 20.0)


def rms(x: np.ndarray) -> float:
    return float(np.sqrt(np.mean(x ** 2) + 1e-12))


def main():
    print("[1/4] Inspecting egg 1080p clip...", flush=True)
    cap = cv2.VideoCapture(str(EGG_MP4))
    egg_bgr = []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        if fr.shape[:2] != (H, W):
            fr = cv2.resize(fr, (W, H), interpolation=cv2.INTER_LANCZOS4)
        egg_bgr.append(fr)
    cap.release()
    n_egg = len(egg_bgr)
    total_frames = MAIN_FRAMES + GAP_FRAMES + n_egg
    print(f"  MAIN={MAIN_FRAMES}f ({MAIN_FRAMES/FPS:.3f}s) | GAP={GAP_FRAMES}f ({GAP_FRAMES/FPS:.3f}s) | EGG={n_egg}f ({n_egg/FPS:.3f}s) | TOTAL={total_frames}f ({total_frames/FPS:.3f}s)", flush=True)

    # Apply strict 138px pure black bars + gentle black fade-in (6f) & fade-out (10f)
    for k in range(n_egg):
        fr = egg_bgr[k].astype(np.float32)
        if k < 6:
            fr *= (k / 6.0)
        elif k >= n_egg - 10:
            fr *= max(0.0, (n_egg - 1 - k) / 10.0)
        out_f = np.clip(fr, 0, 255).astype(np.uint8)
        out_f[:BAR] = 0
        out_f[-BAR:] = 0
        egg_bgr[k] = out_f

    print("[2/4] Building Funk + native SFX easter egg audio master (48kHz float64)...", flush=True)
    main_len = int(round(MAIN_FRAMES / FPS * SR))
    gap_len = int(round(GAP_FRAMES / FPS * SR))
    egg_len = int(round(n_egg / FPS * SR))

    main_aud = load_audio(MAIN_WAV)
    if len(main_aud) < main_len:
        main_aud = np.vstack([main_aud, np.zeros((main_len - len(main_aud), 2))])
    else:
        main_aud = main_aud[:main_len].copy()
    # Gentle 40ms tail fade on main audio to guarantee zero click into silence
    ft = int(0.04 * SR)
    main_aud[-ft:] *= np.linspace(1.0, 0.0, ft)[:, None]

    # Native egg SFX: 45Hz high-pass (SOS) + clear presence
    egg_sfx = load_audio(EGG_MP4)
    if len(egg_sfx) < egg_len:
        egg_sfx = np.vstack([egg_sfx, np.zeros((egg_len - len(egg_sfx), 2))])
    else:
        egg_sfx = egg_sfx[:egg_len].copy()
    sos_hp45 = butter(4, 45.0 / (SR / 2), btype="highpass", output="sos")
    egg_sfx = sosfiltfilt(sos_hp45, egg_sfx, axis=0)
    # Lift native SFX so writing / bike bell / pelican laugh / slap / splash pop cleanly
    egg_sfx *= db(4.0)

    # Exact_2 playful Funk piano stabs (32.50s - 36.58s, pure 1.0x speed!)
    kb = load_audio(EXACT2 / "3 Keyboard.mp3")
    pc = load_audio(EXACT2 / "4 Percussion.mp3")
    bs = load_audio(EXACT2 / "1 Bass.mp3")

    sos_hp120 = butter(4, 120.0 / (SR / 2), btype="highpass", output="sos")
    mus_bed = np.zeros((egg_len, 2), dtype=np.float64)

    bed_end = int(4.08 * SR)  # Hard comedic stop right at the face-slap peak (4.08-4.15s)!
    src_a = int(32.50 * SR)
    src_b = src_a + bed_end
    bed_raw = (
        kb[src_a:src_b] * 1.10
        + pc[src_a:src_b] * 1.25
        + bs[src_a:src_b] * 0.24
    )
    bed_raw = sosfiltfilt(sos_hp120, bed_raw, axis=0)

    # Balance Funk bed softly beneath native SFX (~ -4.5 dB relative RMS in active section)
    sfx_ref = rms(egg_sfx[:bed_end])
    bed_ref = rms(bed_raw)
    bed_gain = (sfx_ref * db(-3.5)) / max(bed_ref, 1e-6)
    bed_raw *= bed_gain

    # Smooth 0.16s fade-in, razor-clean 32ms stop on face-slap!
    fi = int(0.16 * SR)
    fo = int(0.032 * SR)
    bed_raw[:fi] *= np.linspace(0.0, 1.0, fi)[:, None]
    bed_raw[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]
    mus_bed[:bed_end] += bed_raw

    # Playful isolated Funk piano closing sting at 6.18s (as pelican rides off into dawn)
    sting_pos = int(6.18 * SR)
    sting_src_a = int(36.58 * SR)
    sting_dur = min(int(0.68 * SR), egg_len - sting_pos)
    sting_raw = kb[sting_src_a:sting_src_a + sting_dur].copy()
    sting_raw = sosfiltfilt(sos_hp120, sting_raw, axis=0)
    # Match crisp closing note nicely (noticeable cheeky punctuation)
    sting_target_pk = 0.42
    sting_raw *= sting_target_pk / max(float(np.max(np.abs(sting_raw))), 1e-6)
    s_fi = int(0.008 * SR)
    s_fo = int(0.18 * SR)
    sting_raw[:s_fi] *= np.linspace(0.0, 1.0, s_fi)[:, None]
    sting_raw[-s_fo:] *= np.linspace(1.0, 0.0, s_fo)[:, None]
    mus_bed[sting_pos:sting_pos + sting_dur] += sting_raw

    egg_mix = egg_sfx + mus_bed

    # Gentle safety limiter (soft knee tanh above 0.78) so true peak stays well below -1.5 dBTP
    pk_before = float(np.max(np.abs(egg_mix)))
    if pk_before > 0.78:
        egg_mix = np.where(
            np.abs(egg_mix) <= 0.78,
            egg_mix,
            np.sign(egg_mix) * (0.78 + 0.06 * np.tanh((np.abs(egg_mix) - 0.78) / 0.12)),
        )
    # Check loudness balance against main track tail vs overall
    main_rms_db = 20 * np.log10(rms(main_aud))
    egg_rms_db = 20 * np.log10(rms(egg_mix))
    egg_pk_db = 20 * np.log10(float(np.max(np.abs(egg_mix))) + 1e-12)
    print(f"  main_rms={main_rms_db:.2f} dBFS | egg_rms={egg_rms_db:.2f} dBFS | egg_peak={egg_pk_db:.2f} dBFS | bed_gain={bed_gain:.3f}", flush=True)

    # Edge fades on egg mix
    ef_i = int(0.04 * SR)
    ef_o = int(0.22 * SR)
    egg_mix[:ef_i] *= np.linspace(0.0, 1.0, ef_i)[:, None]
    egg_mix[-ef_o:] *= np.linspace(1.0, 0.0, ef_o)[:, None]

    full_aud = np.vstack([main_aud, np.zeros((gap_len, 2), dtype=np.float64), egg_mix])
    assert len(full_aud) == main_len + gap_len + egg_len
    save_wav(OUT_WAV, full_aud)
    print(f"  saved audio master: {OUT_WAV} ({len(full_aud)/SR:.3f}s)", flush=True)

    print("[3/4] Encoding final 1080p master MP4 (MAIN + 1.2s BLACK + 1080p EGG, NO -shortest)...", flush=True)
    # Convert processed egg BGR frames to yuvj420p (bt709 pc)
    conv = sp.Popen(
        ["ffmpeg", "-v", "error", "-nostdin", "-xerror",
         "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=pc",
         "-pix_fmt", "yuvj420p", "-f", "rawvideo", "-"],
        stdin=sp.PIPE, stdout=sp.PIPE,
    )
    yuv_egg_all, _ = conv.communicate(input=b"".join(fr.tobytes() for fr in egg_bgr))
    assert conv.returncode == 0 and len(yuv_egg_all) == n_egg * BYTES

    # Pure black yuvj420p frame (pc full range: Y=0, U=128, V=128)
    black_yuv = (b"\x00" * (W * H)) + (b"\x80" * (W * H // 2))
    assert len(black_yuv) == BYTES

    dec = sp.Popen(
        ["ffmpeg", "-v", "error", "-nostdin", "-xerror",
         "-threads", "4", "-i", str(MAIN_MP4),
         "-map", "0:v:0", "-pix_fmt", "yuvj420p", "-f", "rawvideo", "-"],
        stdout=sp.PIPE, bufsize=2 * BYTES,
    )
    tmp_out = OUT_MP4.with_suffix(".tmp.mp4")
    enc = sp.Popen(
        ["ffmpeg", "-v", "error", "-nostdin", "-xerror", "-y",
         "-colorspace", "bt709", "-color_range", "pc",
         "-f", "rawvideo", "-pixel_format", "yuvj420p", "-video_size", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
         "-i", str(OUT_WAV),
         "-map", "0:v:0", "-map", "1:a:0",
         "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-threads", "7",
         "-pix_fmt", "yuvj420p", "-color_range", "pc", "-colorspace", "bt709",
         "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2",
         "-movflags", "+faststart", str(tmp_out)],
        stdin=sp.PIPE,
    )

    written = 0
    for i in range(MAIN_FRAMES):
        buf = dec.stdout.read(BYTES)
        assert len(buf) == BYTES, f"short read at main frame {i}"
        enc.stdin.write(buf)
        written += 1
    dec.stdout.close()
    dec.wait()
    assert dec.returncode == 0, f"decoder rc={dec.returncode}"

    for _ in range(GAP_FRAMES):
        enc.stdin.write(black_yuv)
        written += 1

    for k in range(n_egg):
        enc.stdin.write(yuv_egg_all[k * BYTES:(k + 1) * BYTES])
        written += 1

    enc.stdin.close()
    enc.wait()
    assert enc.returncode == 0, f"encoder rc={enc.returncode}"
    assert written == total_frames
    if OUT_MP4.exists():
        OUT_MP4.unlink()
    tmp_out.replace(OUT_MP4)

    print("[4/4] Verifying final MP4 & exporting 11.5s tail+egg review preview...", flush=True)
    rc_x = sp.run(["ffmpeg", "-v", "error", "-xerror", "-i", str(OUT_MP4), "-f", "null", "-"]).returncode
    assert rc_x == 0, f"xerror failed rc={rc_x}"

    cap_v = cv2.VideoCapture(str(OUT_MP4))
    out_n = int(cap_v.get(cv2.CAP_PROP_FRAME_COUNT))
    out_fps = cap_v.get(cv2.CAP_PROP_FPS)
    out_w = int(cap_v.get(cv2.CAP_PROP_FRAME_WIDTH))
    out_h = int(cap_v.get(cv2.CAP_PROP_FRAME_HEIGHT))
    # Verify 138px bars across seam & egg frames
    bar_checks = []
    for idx in (3000, 3005, 3020, 3050, 3110, 3160, out_n - 1):
        cap_v.set(cv2.CAP_PROP_POS_FRAMES, min(idx, out_n - 1))
        ok, fr = cap_v.read()
        if ok:
            bar_checks.append((idx, float(fr[:BAR].mean()), float(fr[-BAR:].mean())))
    cap_v.release()

    # Export preview 02:02.00 to end (for visual+audio review)
    sp.run([
        "ffmpeg", "-v", "error", "-y", "-ss", "122.0", "-i", str(OUT_MP4),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-vf", "scale=960:540",
        "-c:a", "aac", "-b:a", "192k", str(PREVIEW_MP4)
    ], check=True)

    sha = hashlib.sha256(OUT_MP4.read_bytes()).hexdigest()
    sz_mb = OUT_MP4.stat().st_size / 1024 / 1024
    print(f"FINAL_MP4: {OUT_MP4}")
    print(f"  {out_w}x{out_h} @ {out_fps:.3f}fps | frames={out_n} (expected {total_frames}) | dur={out_n/out_fps:.3f}s")
    print(f"  size={sz_mb:.2f} MB | sha256_12={sha[:12]} | XERROR_EXIT={rc_x}")
    print(f"  bar_means: " + ", ".join(f"F{i}(t={t:.4f},b={b:.4f})" for i, t, b in bar_checks))
    print(f"  PREVIEW: {PREVIEW_MP4} ({PREVIEW_MP4.stat().st_size/1024/1024:.2f} MB)")
    print(f"DONE in {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
