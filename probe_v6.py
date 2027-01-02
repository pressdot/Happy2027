import cv2
import numpy as np
from pathlib import Path

videos_dir = Path(r"D:\2026\videos")
out_dir = Path(r"D:\2026\style_d\V9_probe")

def save_contact_sheet(frames, labels, filename, cols=6, thumb_w=282, thumb_h=160):
    rows = (len(frames) + cols - 1) // cols
    sheet = np.zeros((rows * thumb_h, cols * thumb_w, 3), dtype=np.uint8)
    for idx, (frame, label) in enumerate(zip(frames, labels)):
        r = idx // cols
        c = idx % cols
        thumb = cv2.resize(frame, (thumb_w, thumb_h))
        cv2.putText(thumb, str(label), (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        sheet[r*thumb_h:(r+1)*thumb_h, c*thumb_w:(c+1)*thumb_w] = thumb
    cv2.imwrite(str(out_dir / filename), sheet)
    print(f"Saved: {filename}")

cap_v6 = cv2.VideoCapture(str(videos_dir / "FULL_2026_AI_BATTLE_styleD_V6_final.mp4"))

def probe_v6_range(start_f, end_f, step, name, cols=6):
    frames, labels = [], []
    for f in range(start_f, end_f + 1, step):
        cap_v6.set(cv2.CAP_PROP_POS_FRAMES, f)
        ret, frame = cap_v6.read()
        if ret:
            frames.append(frame)
            labels.append(f"V6_F{f}")
    save_contact_sheet(frames, labels, name, cols=cols)

# 1. Whale & Cat pan
probe_v6_range(535, 560, 1, "v6_535_560_whale.jpg", cols=6)
probe_v6_range(655, 695, 1, "v6_655_695_cat.jpg", cols=7)

# 2. Chain drop & shoe
probe_v6_range(730, 765, 1, "v6_730_765_chain_shoe.jpg", cols=6)

# 3. Fish hold & tail
probe_v6_range(1300, 1375, 2, "v6_1300_1375_tail.jpg", cols=6)

# 4. Cloud & shield
probe_v6_range(1415, 1450, 1, "v6_1415_1450_cloud.jpg", cols=6)

# 5. Claude bound & Fish gag
probe_v6_range(1840, 1880, 1, "v6_1840_1880_bound.jpg", cols=6)
probe_v6_range(1880, 1960, 2, "v6_1880_1960_fish_gag.jpg", cols=7)

# 6. Skydive
probe_v6_range(2040, 2060, 1, "v6_2040_2060_skydive.jpg", cols=6)

# 7. Paper corner drop
probe_v6_range(2240, 2265, 1, "v6_2240_2265_paper.jpg", cols=6)

# 8. Red wall & Dawn
probe_v6_range(2335, 2400, 2, "v6_2335_2400_wall_dawn.jpg", cols=6)

cap_v6.release()
print("All V6 probes done.")
