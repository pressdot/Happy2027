import cv2
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

video_path = Path(r"D:\2026\videos\FULL_2026_AI_BATTLE_styleD_V9_preview.mp4")
out_path = Path(r"D:\2026\style_d\V9_全新绘制\V9_preview_cuts.jpg")

cap = cv2.VideoCapture(str(video_path))

sections = [
    {
        "title": "1. #02 墨浪露星 (v7_A 0..27 压缩至 17 帧，沿用优质转场)",
        "frames": [235, 236, 245, 253],
        "labels": ["V6 F235 首冲墨浪 (9.79s)", "v7_A 切入墨浪退开 (9.83s)", "v7_A 星芒升空 (10.21s)", "V6 F236 接原片星芒 (10.54s)"]
    },
    {
        "title": "2. 问题1 · 鲸浪越栏 (v9_02 替换平静画架，直切 F550 卷浪)",
        "frames": [557, 558, 607, 609],
        "labels": ["V6 F541 鲸跃饱满 (23.21s)", "v9_02 鲸浪越过栏杆 (23.25s)", "豆包惊起画笔飞出 (25.29s)", "V6 F550 直切卷浪翻画架 (25.38s)"]
    },
    {
        "title": "3. 问题2 · 抬镜寻猫减速 (光流柔和拉长至 40 帧，前快后慢)",
        "frames": [716, 717, 745, 757],
        "labels": ["豆包跑出画 (29.83s)", "抬镜追鹈鹕 (29.88s)", "接近睡猫平滑慢放 (31.04s)", "睡猫居中定格接原速 (31.54s)"]
    },
    {
        "title": "4. 问题3 · 落链压制 (v9_04 避开左右对调，直切 F757 打滑)",
        "frames": [807, 808, 859, 860],
        "labels": ["V6 F735 锁链下落前 (33.63s)", "v9_04 双链下压三人位 (33.67s)", "推近鞋踩石子特写 (35.79s)", "V6 F757 鞋跟打滑飞石 (35.83s)"]
    },
    {
        "title": "5. 问题4 · 小肥鱼去停顿 (切同向尾尖直通 F1365，砍掉1.8s)",
        "frames": [1421, 1422, 1423, 1478],
        "labels": ["GLM 拿盒跑向右缘 (59.21s)", "尾尖经右缘出画 (59.25s)", "F1365 同向尾尖直切 (59.29s)", "接 v7_B 蓝盒离场 (61.58s)"]
    },
    {
        "title": "6. 问题5 · 绿+红双线黑场回插 (严格保留17帧纯黑与原声静默)",
        "frames": [1499, 1515, 1530, 1568],
        "labels": ["v7_B 蓝盒离场出画 (62.46s)", "part05 绿线破石 (63.12s)", "17帧纯黑原声停顿 (63.75s)", "红线落入接暗云地球盾 (65.33s)"]
    },
    {
        "title": "7. 问题6 · Claude受缚 + 小鱼特写 + 破链突进 (避开金羽与自由Claude)",
        "frames": [1949, 1970, 2010, 2050],
        "labels": ["Claude高空锁链受缚 (81.21s)", "小肥鱼居中特写噗烟 (82.08s)", "白龙蓄拳压翼突进 (83.75s)", "拳锋压链爆发断裂 (85.42s)"]
    },
    {
        "title": "8. 问题7 · 第二拳红墙急停 + 10帧静默 + 晶片入掌扶肩 (替换泛白段)",
        "frames": [2379, 2445, 2448, 2520],
        "labels": ["小龙虾捧晶片抬头 (99.12s)", "白龙贴雪红墙急停 (101.88s)", "急停后10帧静默呼吸 (102.00s)", "撤肘松指晶片入掌扶肩 (105.00s)"]
    }
]

thumb_w, thumb_h = 320, 180
font_title = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 18)
font_label = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 13)

sheet_rows = []

for sec in sections:
    # 38px title banner
    banner = np.zeros((38, thumb_w * 4, 3), dtype=np.uint8)
    banner[:] = (35, 30, 26)  # dark warm slate
    pil_banner = Image.fromarray(banner)
    draw_b = ImageDraw.Draw(pil_banner)
    draw_b.text((15, 8), sec["title"], font=font_title, fill=(255, 215, 0))
    banner = np.array(pil_banner)
    
    row_img = np.zeros((thumb_h, thumb_w * 4, 3), dtype=np.uint8)
    for p_i, (f_num, lbl) in enumerate(zip(sec["frames"], sec["labels"])):
        cap.set(cv2.CAP_PROP_POS_FRAMES, f_num)
        ret, frame = cap.read()
        if not ret:
            frame = np.zeros((480, 848, 3), dtype=np.uint8)
        thumb = cv2.resize(frame, (thumb_w, thumb_h))
        # Draw frame border
        cv2.rectangle(thumb, (0, 0), (thumb_w-1, thumb_h-1), (70, 70, 70), 1)
        # Overlay label bar at bottom
        cv2.rectangle(thumb, (0, thumb_h - 26), (thumb_w, thumb_h), (0, 0, 0), -1)
        
        # Render text with Pillow
        pil_thumb = Image.fromarray(thumb)
        draw_t = ImageDraw.Draw(pil_thumb)
        text_str = f"F{f_num:04d} | {lbl}"
        draw_t.text((6, thumb_h - 22), text_str, font=font_label, fill=(240, 240, 240))
        thumb = np.array(pil_thumb)
        
        row_img[:, p_i*thumb_w:(p_i+1)*thumb_w] = thumb
        
    sheet_rows.append(np.vstack([banner, row_img]))

cap.release()

full_sheet = np.vstack(sheet_rows)

success, encoded_img = cv2.imencode(".jpg", full_sheet, [cv2.IMWRITE_JPEG_QUALITY, 95])
assert success
encoded_img.tofile(str(out_path))

print(f"Successfully generated {out_path} ({full_sheet.shape[1]}x{full_sheet.shape[0]})")
