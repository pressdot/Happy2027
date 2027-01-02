'''Zero-cost frame-accurate visual cleanup for V18_1080p_VFX01.mp4.
Preserves exact 1920x1080 @ 24fps, 3,006 frames (125.250s), strict 138px top/bottom black bars,
and original audio stream (-c:a copy). Never overwrites any source file.

Fixes applied:
  1. F782 (00:32.58): Single duplicate/freeze frame replaced with bidirectional Farneback
     optical-flow interpolated midpoint between F781 and F783.
  2. F838-F877 (00:34.92-00:36.54, 40 frames): Style jump into coarse-ink v9_04 F00-F39
     replaced 1:1 with continuous native frames F56-F95 from styleD_v3_02_cat_shock_4s.mp4
     (plus tiny luminance match on entry). F878-F888 (foot-on-stone close-up, v9_04 F40-F50)
     gently softened (55% mild bilateral + 45% orig) and warm-balanced to blend smoothly.
  3. F1254, F1256-F1258 (00:52.25-00:52.42): Duplicate frames inside v4_08 segment replaced
     with smooth bidirectional optical-flow interpolation between neighboring real frames
     (F1253->F1255 for F1254, and F1255->F1259 for F1256/F1257/F1258).
  4. F1266-F1269 (00:52.75-00:52.88): 4-frame freeze at v6_02 F0/F1 replaced with smooth
     bidirectional optical-flow ramp from F1265 (v6_02 F0) to F1270 (v6_02 F2).
'''
from pathlib import Path
import subprocess as sp
import cv2
import numpy as np

ROOT = Path(r'd:\2026\videos_1080p')
VIDEO_IN = ROOT / 'FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01.mp4'
VIDEO_OUT = ROOT / 'FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN.mp4'
V3_02 = ROOT / 'styleD_v3_02_cat_shock_4s.mp4'

W, H = 1920, 1080
BAR = 138
FPS = 24
TOTAL_FRAMES = 3006


def mask_bars(fr):
    out = fr.copy()
    out[:BAR, :] = 0
    out[-BAR:, :] = 0
    return out


def flow_interp(fa, fb, alpha):
    '''Bidirectional Farneback optical-flow frame interpolation on active 2.39:1 area.'''
    a = fa[BAR:H - BAR, :]
    b = fb[BAR:H - BAR, :]
    ah, aw = a.shape[:2]

    # Compute dense flow at half-res for speed & stability, then upsample flow field
    ga = cv2.cvtColor(cv2.resize(a, (aw // 2, ah // 2)), cv2.COLOR_BGR2GRAY)
    gb = cv2.cvtColor(cv2.resize(b, (aw // 2, ah // 2)), cv2.COLOR_BGR2GRAY)
    flow_ab_s = cv2.calcOpticalFlowFarneback(ga, gb, None, 0.5, 4, 21, 3, 5, 1.2, 0)
    flow_ba_s = cv2.calcOpticalFlowFarneback(gb, ga, None, 0.5, 4, 21, 3, 5, 1.2, 0)
    flow_ab = cv2.resize(flow_ab_s, (aw, ah)) * 2.0
    flow_ba = cv2.resize(flow_ba_s, (aw, ah)) * 2.0

    gx, gy = np.meshgrid(np.arange(aw, dtype=np.float32), np.arange(ah, dtype=np.float32))
    map_ab_x = gx - alpha * flow_ab[..., 0]
    map_ab_y = gy - alpha * flow_ab[..., 1]
    map_ba_x = gx - (1.0 - alpha) * flow_ba[..., 0]
    map_ba_y = gy - (1.0 - alpha) * flow_ba[..., 1]

    wa = cv2.remap(a, map_ab_x, map_ab_y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    wb = cv2.remap(b, map_ba_x, map_ba_y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    blended = cv2.addWeighted(wa, 1.0 - alpha, wb, alpha, 0.0)

    out = np.zeros_like(fa)
    out[BAR:H - BAR, :] = blended
    return out


def soften_transition(fr):
    '''Mildly tame coarse-ink harshness & add slight warm tint to match dusk scene.'''
    act = fr[BAR:H - BAR, :]
    smooth = cv2.bilateralFilter(act, d=5, sigmaColor=22, sigmaSpace=22)
    mix = cv2.addWeighted(smooth, 0.55, act, 0.45, 0.0).astype(np.float32)
    # Slight warm shift: B -3, R +3
    mix[..., 0] = np.clip(mix[..., 0] - 3.0, 0, 255)
    mix[..., 2] = np.clip(mix[..., 2] + 3.0, 0, 255)
    out = np.zeros_like(fr)
    out[BAR:H - BAR, :] = mix.astype(np.uint8)
    return out


def main():
    # Preload needed frames from styleD_v3_02_cat_shock_4s.mp4 (F55..F95)
    print('Loading replacement frames F55..F95 from styleD_v3_02_cat_shock_4s.mp4...', flush=True)
    c_v3 = cv2.VideoCapture(str(V3_02))
    v3_map = {}
    for fi in range(55, 96):
        c_v3.set(cv2.CAP_PROP_POS_FRAMES, fi)
        ret, fr = c_v3.read()
        if not ret:
            raise RuntimeError(f'Failed to read v3_02 frame {fi}')
        v3_map[fi] = mask_bars(fr)
    c_v3.release()

    # Preload specific anchor frames from VIDEO_IN for optical-flow interpolation
    print('Preloading anchor frames for optical-flow interpolation...', flush=True)
    needed_anchors = {781, 783, 837, 1253, 1255, 1259, 1265, 1270}
    cap_a = cv2.VideoCapture(str(VIDEO_IN))
    anchors = {}
    for fi in sorted(needed_anchors):
        cap_a.set(cv2.CAP_PROP_POS_FRAMES, fi)
        ret, fr = cap_a.read()
        if not ret:
            raise RuntimeError(f'Failed to read anchor frame {fi}')
        anchors[fi] = mask_bars(fr)
    cap_a.release()

    # Precompute interpolated frames
    print('Computing optical-flow interpolated frames...', flush=True)
    replacements = {}
    # 1. F782 (00:32.58)
    replacements[782] = flow_interp(anchors[781], anchors[783], 0.50)

    # 2. F838..F877 (00:34.92..00:36.54) -> v3_02 F56..F95 with subtle luminance match
    ref_mean = float(anchors[837][BAR:H - BAR, :].mean())
    src_mean = float(v3_map[55][BAR:H - BAR, :].mean())
    lum_shift = float(np.clip(ref_mean - src_mean, -10.0, 10.0))
    print(f'  v3_02 luminance alignment shift: {lum_shift:+.2f}', flush=True)
    for idx, dst_f in enumerate(range(838, 878)):
        src_f = 56 + idx
        fr = v3_map[src_f].astype(np.float32)
        # Keep slight matching shift fading gently over first 12 frames so it feels 100% native
        w = max(0.0, 1.0 - idx / 20.0) if idx < 20 else 0.0
        fr[BAR:H - BAR, :] = np.clip(fr[BAR:H - BAR, :] + lum_shift * w, 0, 255)
        replacements[dst_f] = mask_bars(fr.astype(np.uint8))

    # 3. F1254 (between F1253 and F1255)
    replacements[1254] = flow_interp(anchors[1253], anchors[1255], 0.50)
    #    F1256, F1257, F1258 (between F1255 and F1259)
    replacements[1256] = flow_interp(anchors[1255], anchors[1259], 0.25)
    replacements[1257] = flow_interp(anchors[1255], anchors[1259], 0.50)
    replacements[1258] = flow_interp(anchors[1255], anchors[1259], 0.75)

    # 4. F1266, F1267, F1268, F1269 (between F1265 and F1270)
    replacements[1266] = flow_interp(anchors[1265], anchors[1270], 0.20)
    replacements[1267] = flow_interp(anchors[1265], anchors[1270], 0.40)
    replacements[1268] = flow_interp(anchors[1265], anchors[1270], 0.60)
    replacements[1269] = flow_interp(anchors[1265], anchors[1270], 0.80)

    print(f'Prepared {len(replacements)} replacement frames (+11 mild soft-blend frames F878..F888).', flush=True)

    # Stream exact 3,006 frames into ffmpeg (lossless-grade CRF 15, original audio copied)
    cmd = [
        'ffmpeg', '-v', 'error', '-y',
        '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-i', str(VIDEO_IN),
        '-map', '0:v:0', '-map', '1:a:0',
        '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-pix_fmt', 'yuv420p',
        '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
        '-c:a', 'copy',
        '-movflags', '+faststart',
        str(VIDEO_OUT)
    ]
    proc = sp.Popen(cmd, stdin=sp.PIPE)
    cap_in = cv2.VideoCapture(str(VIDEO_IN))

    written = 0
    try:
        while True:
            ret, fr = cap_in.read()
            if not ret:
                break
            if written in replacements:
                out_fr = replacements[written]
            elif 878 <= written <= 888:
                out_fr = soften_transition(fr)
            else:
                out_fr = fr
            proc.stdin.write(out_fr.tobytes())
            written += 1
            if written % 500 == 0:
                print(f'  Processed {written}/{TOTAL_FRAMES} frames...', flush=True)
    finally:
        cap_in.release()
        proc.stdin.close()
        rc = proc.wait()

    if rc != 0:
        raise RuntimeError(f'ffmpeg failed with rc={rc}')
    print(f'DONE: {VIDEO_OUT} | frames={written} | size={VIDEO_OUT.stat().st_size / 1024 / 1024:.2f} MB', flush=True)


if __name__ == '__main__':
    main()
