import cv2
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

video_path = Path(r"D:\2026\videos\FULL_2026_AI_BATTLE_styleD_V9_final.mp4")
out_path = Path(r"D:\2026\style_d\V9_全新绘制\V9_final_cuts.jpg")

cap = cv2.VideoCapture(str(video_path))
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

# 1. Verify black bars (frame[:62] == 0, frame[-62:] == 0) across sampled frames
worst_top_mean = 0.0
worst_bot_mean = 0.0
for f in range(0, total_frames, 50):
    cap.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap.read()
    if ret:
        top_mean = frame[:62].mean()
        bot_mean = frame[-62:].mean()
        if top_mean > worst_top_mean: worst_top_mean = top_mean
        if bot_mean > worst_bot_mean: worst_bot_mean = bot_mean

print(f"Black bar check: worst top mean={worst_top_mean:.4f}, worst bottom mean={worst_bot_mean:.4f}")

# 2. Timeline cut points for V9 Final:
# 00: V6_Intro [0..235] (236)
# 01: v7_A_Ink_Star [236..252] (17)
# 02: V6_Whale_Leap [253..557] (305)
# 03: v9_02_Wave_Over_Rail [558..608] (51)
# 04: V6_Easel_Flee_FullSpeed [609..722] (114)
# 05: V6_Cat_Pan_Slow [723..762] (40)
# 06: V6_Cat_Wake_Chain [763..813] (51)
# 07: v9_04_Chain_Pressure [814..865] (52)
# 08: V6_Catch_Chibi_Stand [866..1355] (490)
# 09: v9_06_Chibi_Hug_GLM_Dash [1356..1428] (73)
# 10: V6_GLM_Solo_Arch [1429..1475] (47)
# 11: P05_Green_Black17_Red [1476..1543] (68)
# 12: v7_B_Night_GLM_Exit [1544..1565] (22)
# 13: V6_Cloud_Shield_Gemini [1566..1946] (381)
# 14: V6_Claude_Bound [1947..1967] (21)
# 15: v9_10_Fish_Gag_FullFrame [1968..2035] (68)
# 16: v9_11_Dash_Forward [2036..2073] (38)
# 17: v9_13_Chain_Shatter [2074..2095] (22)
# 18: V6_Skydive_Ascent [2096..2293] (198)
# 19: v7_D_Paper_Corner_Drop [2294..2332] (39)
# 20: V6_Lobster_Catch_LookUp [2333..2405] (73)
# 21: v9_16_Dive_RedWall_Brake [2406..2473] (68)
# 22: v9_16_Wall_Hold_Silence [2474..2483] (10)
# 23: v9_18_Reconcile_Night [2484..2553] (70)
# 24: v9_21_Dawn_Rise_Turn [2554..2624] (71)
# 25: v9_22_Nine_Walk_To_Dawn [2625..2721] (97)

sections = [
    {
        "title": "1. #02 墨浪露星 (v7_A 0..27 压缩至 17 帧，保持不变)",
        "frames": [235, 236, 245, 253],
        "labels": ["V6 F235 首冲墨浪 (9.79s)", "v7_A 墨浪退开 (9.83s)", "v7_A 四芒星现 (10.21s)", "V6 F236 接原片星芒 (10.54s)"]
    },
    {
        "title": "2. 问题 1 · 鲸浪越栏 (v9_02 替换平静画架，保持不变)",
        "frames": [557, 558, 607, 609],
        "labels": ["V6 F541 鲸跃饱满 (23.21s)", "v9_02 鲸浪越过栏杆 (23.25s)", "豆包惊起飞笔 (25.29s)", "V6 F550 直切卷浪翻画架 (25.38s)"]
    },
    {
        "title": "3. 问题 2 · 抬镜寻猫减速 (微调起点 F664 奶龙出画，40 帧 Ease-Out 光流)",
        "frames": [722, 723, 750, 763],
        "labels": ["F664 奶龙彻底出画 (30.08s)", "纯白栏杆抬镜 (30.12s)", "接近睡猫缓出慢放 (31.25s)", "睡猫居中定格接原速 (31.79s)"]
    },
    {
        "title": "4. 问题 3 · 落链压制 (v9_04 避开左右对调，直切 F757 鞋跟打滑)",
        "frames": [813, 814, 864, 866],
        "labels": ["V6 F735 锁链下落前 (33.88s)", "v9_04 双链下压三人位 (33.92s)", "推近鞋踩石子特写 (36.00s)", "V6 F757 鞋跟打滑飞石 (36.08s)"]
    },
    {
        "title": "5. 问题 4 · 小肥鱼扑怀 + GLM 偷盒 (合入 v9_06，直切 F1373 独穿拱廊)",
        "frames": [1355, 1356, 1427, 1429],
        "labels": ["小肥鱼站稳迈步前 (56.46s)", "v9_06 一跃扑入Claude怀 (56.50s)", "GLM抄蓝盒狂奔 (59.46s)", "V6 F1373 独冲白石拱廊 (59.54s)"]
    },
    {
        "title": "6. 问题 5 · 绿+红双线黑场回插 (先地裂黑场17帧，再接 v7_B 夜色拱廊)",
        "frames": [1475, 1495, 1515, 1544],
        "labels": ["GLM黄昏拱廊尾尖离场 (61.46s)", "part05 绿线地裂 (62.29s)", "17帧纯黑原声停顿 (63.12s)", "v7_B 夜色拱廊抱盒离场 (64.33s)"]
    },
    {
        "title": "7. 问题 6 · Claude高空受缚 + 全画幅小鱼呆毛星 + 燃爆双拳",
        "frames": [1947, 1968, 2036, 2074],
        "labels": ["Claude高空锁链受缚 (81.12s)", "v9_10 全画幅呆毛星 (82.00s)", "v9_11 白龙蓄拳突进 (84.83s)", "v9_13 拳锋压链爆裂 (86.42s)"]
    },
    {
        "title": "8. 问题 7 · 红墙急停 + 晶片入掌 + 晨曦起身 + 九人背影谢幕",
        "frames": [2473, 2484, 2554, 2625],
        "labels": ["红墙急停10帧静默 (103.04s)", "v9_18 晶片入掌扶肩 (103.50s)", "v9_21 晨曦扶臂起身 (106.42s)", "v9_22 九人走向2027朝阳 (109.38s)"]
    }
]

thumb_w, thumb_h = 320, 180
font_title = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 18)
font_label = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 13)

sheet_rows = []

for sec in sections:
    banner = np.zeros((38, thumb_w * 4, 3), dtype=np.uint8)
    banner[:] = (32, 28, 24)
    pil_banner = Image.fromarray(banner)
    draw_b = ImageDraw.Draw(pil_banner)
    draw_b.text((15, 8), sec["title"], font=font_title, fill=(255, 215, 0))
    banner = np.array(pil_banner)
    
    row_img = np.zeros((thumb_h, thumb_w * 4, 3), dtype=np.uint8)
    for p_i, (f_num, lbl) in enumerate(zip(sec["frames"], sec["labels"])):
        cap.set(cv2.CAP_PROP_POS_FRAMES, min(f_num, total_frames - 1))
        ret, frame = cap.read()
        if not ret:
            frame = np.zeros((480, 848, 3), dtype=np.uint8)
        thumb = cv2.resize(frame, (thumb_w, thumb_h))
        cv2.rectangle(thumb, (0, 0), (thumb_w-1, thumb_h-1), (70, 70, 70), 1)
        cv2.rectangle(thumb, (0, thumb_h - 26), (thumb_w, thumb_h), (0, 0, 0), -1)
        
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
