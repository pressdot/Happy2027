# 《破界·诸神混战》V4 Batch 4（V4-13..16）

- taskTraceId 620c3a67-04b3-485f-8ce3-d809fb723c74
- 记录时间 2026-12-31T11:42:22.808+08:00，所有时间均为北京时间。
- image_to_video，model=kling-video-v4_5_preview，resolution=480p，aspect_ratio=16:9，imageCount=1。四条按序串行各提交一次（零重试、零 429、零队列限制）。
- 提示词源文件 D:/2026/prompts/styleD_v4_16clips.md，新帧目录 D:/2026/style_d/v4/kling_16x9/（v4_13 尾帧复用 D:/2026/style_d/kling_16x9/shot_fix_18_google_heist.png，v4_16 尾帧复用 D:/2026/style_d/kling_16x9/shot_fix_20_styleD_dawn.png）。
- 本批初始余额 296.0，各条提交前实测余额：296.0 → 256.0 → 212.0 → 196.0，批次收尾实测余额 180.0（注：期间与 Batch 3 并发共享同一账户，总减少 116.0 = 本批 60.0 + Batch 3 56.0）。本批四条回执 creditsConsumed 合计 60.0，预期扣费 60.0，差额 0。
- 无水印文件均由宿主机 Python 取自 urlWithoutWatermark。视频流按总帧数与帧率计算，每条比标称多 1 帧。音轨按 soun / stsd / mp4a / esds 确认 AAC-LC，时长按 stts 与 mdhd 计算。
- 临时目录已删除，`Test-Path -LiteralPath 'D:\2026\tmp_v4_b4'` 返回 False。

## 13. v4_13_skydive_heist（3s）

- 提示词源文件第 13 节 text 代码块，647 字符（含内部换行）。
- 首帧 v4_13_start.png，尾帧 D:/2026/style_d/kling_16x9/shot_fix_18_google_heist.png。
- 提交前余额 296.0，creditsConsumed=12.0。
- generationId Aes8cx0KsJ24U_sn_BgM7gZ3j6dhw5WI7zBzM4vPV4LLRTz6NNCEg6w4uQbQhyw-p13AZJCO
- 状态 QUEUING → COMPLETED
- 服务端创建 2026-12-31T11:34:37.024+08:00，完成 2026-12-31T11:36:53.296+08:00
- 渲染中 workRef 首次查询已完成，未观测到
- 完成态 workRef AQnPZLEy2ClUz5nrVdOYZ0wqdY2OJBnkQx75SN0b9678E4_MOC2qNGrtlILctI7HqFGC_jek
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日11:36前操作。
- 输出 D:/2026/videos/styleD_v4_13_skydive_heist_3s.mp4
- 落盘 2205343 字节，前 12 字节 ftyp 通过。
- SHA-256 9198c5ae20ff5dfb0dfc06681a54d35e5ea2630a664997ef0d8dc70d8ea1aabb
- 视频 848×480，24 fps，逐帧解码 73/73 通过（bad=0），3.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道，stsz 133 包，stts 3.088118 秒 / mdhd 3.088118 秒。

## 14. v4_14_redline_lastsec（4s）

- 提示词源文件第 14 节 text 代码块，846 字符（含内部换行）。
- 首帧 v4_14_lobster_no_wall.png，尾帧 v4_14_tail.png。
- 提交前余额 256.0，creditsConsumed=16.0。
- generationId Af05b3t4bjv8Y_Z51qmlWA-m1-C79tctSfvkHoZxEHv_KwilYUp0HtplIqkA1Y38RQeyhezW
- 状态 QUEUING → COMPLETED
- 服务端创建 2026-12-31T11:35:53.671+08:00，完成 2026-12-31T11:38:09.428+08:00
- 渲染中 workRef 首次查询已完成，未观测到
- 完成态 workRef AczUTAjV4RuF1pehZK-84oQCMr1vTZgkk6_E2bLWUSKGAi-74oeWN9u3uLhQz1ktc58pR2-S
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日11:38前操作。
- 输出 D:/2026/videos/styleD_v4_14_redline_lastsec_4s.mp4
- 落盘 3684422 字节，前 12 字节 ftyp 通过。
- SHA-256 f13ec47befa53b158e3b388d152fa930df7288d8d1b4e43cff9b49fb53784edf
- 视频 848×480，24 fps，逐帧解码 97/97 通过（bad=0），4.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道，stsz 176 包，stts 4.086712 秒 / mdhd 4.086712 秒。

## 15. v4_15_chibi_ds_gag（4s）

- 提示词源文件第 15 节 text 代码块，966 字符（含内部换行）。
- 首帧 v4_15_chibi_ds_transform.png，严格省略 tail_image。
- 提交前余额 212.0，creditsConsumed=16.0。
- generationId AdN3QY4h6vOB-nHiCN83XQX0g7YGHqYR7rrX1DJdgl3d-19ZTJRMpKOl6zCDD9Kyo5CTZYEq
- 状态 QUEUING → RUNNING → COMPLETED
- 服务端创建 2026-12-31T11:37:09.595+08:00，完成 2026-12-31T11:39:41.154+08:00
- 渲染中 workRef ASkAWnti4v8ClCh1H0OTlPn5o5nRkcmq8iWuiRRD2sjP_8-sPy0KsP1yQiEgJV1LfXgmBc8H
- 完成态 workRef AWMrfJDMHfGFChV-ugzA3-IIjso9PYvb14kLp8ynCXijlWwrqcObyk7LW-4FOJI1CstJF1X_
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日11:39前操作。
- 输出 D:/2026/videos/styleD_v4_15_chibi_ds_gag_4s.mp4
- 落盘 5364728 字节，前 12 字节 ftyp 通过。
- SHA-256 6b826f48b84c064b56ebe5e894fea2602455ef9c4922e3874c2a21d70494bbd9
- 视频 848×480，24 fps，逐帧解码 97/97 通过（bad=0），4.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道，stsz 176 包，stts 4.086712 秒 / mdhd 4.086712 秒。

## 16. v4_16_dawn_reunion（4s）

- 提示词源文件第 16 节 text 代码块，862 字符（含内部换行）。
- 首帧 v4_16_start.png，尾帧 D:/2026/style_d/kling_16x9/shot_fix_20_styleD_dawn.png。
- 提交前余额 196.0，creditsConsumed=16.0。
- generationId AY-fr_Yk0TduFYNU12ANw8zocg0xlswWAhoDAYIiMtS4jh_Aiuo4VEVjWiZVLuqGfB41w25V
- 状态 QUEUING → RUNNING → COMPLETED
- 服务端创建 2026-12-31T11:38:25.708+08:00，完成 2026-12-31T11:40:38.942+08:00
- 渲染中 workRef AdKrm8jNTok9SrXXCjatoXrhqairSxZJKr_6anfMH35f0y6vfYOFjv9VjW-nGJI479-a6ace
- 完成态 workRef AUqmgsQOxWqVh3OY4XrKcj-5Ni5S7GXtu2-W5Ik-k4tHE6z8jmmHdwGWSwF5YEKLk-yuHI4T
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日11:40前操作。
- 输出 D:/2026/videos/styleD_v4_16_dawn_reunion_4s.mp4
- 落盘 3794783 字节，前 12 字节 ftyp 通过。
- SHA-256 94de2313f34c339758d4afaa279f8559be9794d2a0c7d0a5fb11c1725ddeeac5
- 视频 848×480，24 fps，逐帧解码 97/97 通过（bad=0），4.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道，stsz 176 包，stts 4.086712 秒 / mdhd 4.086712 秒。
