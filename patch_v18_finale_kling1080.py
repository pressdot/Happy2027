"""
将升级为可灵 4.5 原生 1080p 的 SR-10 (styleD_v10_03.mp4) 与 SR-11 (styleD_v15_22C.mp4)
精确重过一遍 V18 VFX01 (snow + dawn 朝阳丁达尔光束)，无缝合入最新 CLEAN_V2 + EXACT2_V4 成片!
严格保持:
  - 1920x1080 @ 24.0 fps
  - 严格 3,006 帧 (125.250s, 严禁 -shortest 裁掉尾帧!)
  - 上下 138px 纯黑 2.39:1 宽银幕
  - bt709 / color_range pc / yuvj420p (与 render.py 完全一致零色差)
  - 音频直接无损封装 FINAL_2026_AI_BATTLE_MIX_V18_EXACT2_V4.wav (AAC 320k 48kHz)
"""
from pathlib import Path
import subprocess as sp
import sys
import time
import cv2
import numpy as np

t0 = time.time()
ROOT = Path(r"D:\2026")
DIR_1080 = ROOT / "videos_1080p"
SRC_BASE = DIR_1080 / "FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2_EXACT2_V4.mp4"
AUDIO_WAV = ROOT / "Suno" / "FINAL_2026_AI_BATTLE_MIX_V18_EXACT2_V4.wav"
OUT_MP4 = DIR_1080 / "FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2_EXACT2_V4_FINALE1080.mp4"

CLIP_18B = DIR_1080 / "styleD_v15_18B.mp4"
CLIP_10_03 = DIR_1080 / "styleD_v10_03.mp4"
CLIP_22C = DIR_1080 / "styleD_v15_22C.mp4"

sys.path.insert(0, str(ROOT / "style_d" / "v18" / "post"))
from timeline import process as vfx01_process

W, H, FPS = 1920, 1080, 24
BAR = 138
TOTAL_FRAMES = 3006
KEEP_FRAMES = 2838  # F0000..F2837
BYTES = W * 1620    # yuvj420p frame size

ff = ["ffmpeg", "-v", "error", "-nostdin", "-xerror"]


def read_clip_frames(path: Path):
    cap = cv2.VideoCapture(str(path))
    frames = []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        if fr.shape[:2] != (H, W):
            fr = cv2.resize(fr, (W, H), interpolation=cv2.INTER_LANCZOS4)
        fr[:BAR] = 0
        fr[-BAR:] = 0
        frames.append(fr)
    cap.release()
    assert len(frames) > 10, f"Too few frames in {path}: {len(frames)}"
    return frames


def blend2(prev_f: np.ndarray, cur_f0: np.ndarray, cur_f1: np.ndarray):
    b0 = cv2.addWeighted(prev_f, 0.55, cur_f0, 0.45, 0)
    b1 = cv2.addWeighted(prev_f, 0.20, cur_f1, 0.80, 0)
    b0[:BAR] = 0; b0[-BAR:] = 0
    b1[:BAR] = 0; b1[-BAR:] = 0
    return b0, b1


def main():
    print("[1/4] Reading new Kling 1080p finale clips & seam anchor from v15_18B...", flush=True)
    f_18b = read_clip_frames(CLIP_18B)
    f_10_03 = read_clip_frames(CLIP_10_03)
    f_22c = read_clip_frames(CLIP_22C)
    print(f"  v15_18B={len(f_18b)}f | v10_03={len(f_10_03)}f | v15_22C={len(f_22c)}f", flush=True)

    # Exact V18 cut logic from render_full_1080p_V18.py:
    # Cut 26: v10_03 (1..97 -> 96f, dst F2838..F2933)
    idx_10 = np.rint(np.linspace(1, min(96, len(f_10_03) - 1), 96)).astype(int)
    seq_10 = [f_10_03[int(k)].copy() for k in idx_10]
    seam_18b_70 = f_18b[min(70, len(f_18b) - 1)]
    seq_10[0], seq_10[1] = blend2(seam_18b_70, f_10_03[0], f_10_03[1])

    # Cut 27: v15_22C (1..73 -> 72f, dst F2934..F3005)
    idx_22 = np.rint(np.linspace(1, min(72, len(f_22c) - 1), 72)).astype(int)
    seq_22 = [f_22c[int(k)].copy() for k in idx_22]
    seam_10_last = f_10_03[min(96, len(f_10_03) - 1)]
    seq_22[0], seq_22[1] = blend2(seam_10_last, f_22c[0], f_22c[1])

    tail_bgr = seq_10 + seq_22
    assert len(tail_bgr) == TOTAL_FRAMES - KEEP_FRAMES == 168

    print("[2/4] Converting 168 tail frames BGR24 -> yuvj420p (bt709 pc) & applying VFX01 dawn rays...", flush=True)
    conv = sp.Popen(
        ff + ["-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
              "-vf", "scale=out_color_matrix=bt709:out_range=pc",
              "-pix_fmt", "yuvj420p", "-f", "rawvideo", "-"],
        stdin=sp.PIPE, stdout=sp.PIPE,
    )
    raw_in = b"".join(fr.tobytes() for fr in tail_bgr)
    yuv_tail_all, _ = conv.communicate(input=raw_in)
    assert conv.returncode == 0 and len(yuv_tail_all) == 168 * BYTES, f"YUV convert failed: {len(yuv_tail_all)}"

    tail_vfx_bytes = []
    for k in range(168):
        fidx = KEEP_FRAMES + k
        raw_f = yuv_tail_all[k * BYTES:(k + 1) * BYTES]
        tail_vfx_bytes.append(vfx01_process(fidx, raw_f))
    print("  VFX01 applied to F2838..F3005 (168 frames) OK.", flush=True)

    print("[3/4] Streaming F0000..F2837 (EXACT2_V4 base) + F2838..F3005 (new Kling 1080p VFX01) + audio...", flush=True)
    dec = sp.Popen(
        ff + ["-threads", "4", "-i", str(SRC_BASE), "-map", "0:v:0", "-pix_fmt", "yuvj420p", "-f", "rawvideo", "-"],
        stdout=sp.PIPE, bufsize=2 * BYTES,
    )
    tmp_out = OUT_MP4.with_suffix(".tmp.mp4")
    enc = sp.Popen(
        ff + ["-y",
              "-colorspace", "bt709", "-color_range", "pc",
              "-f", "rawvideo", "-pixel_format", "yuvj420p", "-video_size", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
              "-i", str(AUDIO_WAV),
              "-map", "0:v:0", "-map", "1:a:0",
              "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-threads", "7",
              "-pix_fmt", "yuvj420p", "-color_range", "pc", "-colorspace", "bt709",
              "-x264-params", "aq-mode=3:aq-strength=0.78:deblock=-1,-1",
              "-video_track_timescale", "12288", "-movie_timescale", "48000",
              "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
              "-movflags", "+faststart", str(tmp_out)],
        stdin=sp.PIPE, bufsize=2 * BYTES,
    )

    written = 0
    try:
        for i in range(KEEP_FRAMES):
            buf = dec.stdout.read(BYTES)
            assert len(buf) == BYTES, f"Short read at F{i}: {len(buf)}"
            enc.stdin.write(buf)
            written += 1
            if i % 600 == 0:
                print(f"  Copied F{i:04d}/{TOTAL_FRAMES} ({time.time()-t0:.1f}s)...", flush=True)
        for b in tail_vfx_bytes:
            enc.stdin.write(b)
            written += 1
        enc.stdin.close()
        dec.stdout.close()
        dec.wait()
        assert enc.wait() == 0, "ffmpeg encode failed!"
    finally:
        for p in (dec, enc):
            if p.poll() is None:
                p.terminate()

    assert written == TOTAL_FRAMES, f"Expected {TOTAL_FRAMES}, wrote {written}"
    print("[4/4] Verifying strict -xerror...", flush=True)
    sp.run(ff + ["-i", str(tmp_out), "-f", "null", "-"], check=True)
    if OUT_MP4.exists():
        OUT_MP4.unlink()
    tmp_out.rename(OUT_MP4)
    print(f"DONE: {OUT_MP4} | frames={written} | size={OUT_MP4.stat().st_size/1024/1024:.2f} MB | elapsed={time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
