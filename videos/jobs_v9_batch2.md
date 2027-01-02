# 《破界·诸神混战》V9 Batch 2（V9-06、10、21、22）

- taskTraceId 490c520c-98d8-4eb0-85a8-30d269bd2366
- 记录时间 2026-12-31T23:10:58.394+08:00，所有时间均为北京时间。
- image_to_video，model=kling-video-v4_5_preview，resolution=480p，aspect_ratio=16:9，imageCount=1。四条按序串行各提交一次（每条间隔 >= 15s，零重试、零 429、零队列限制）。
- 提示词源文件 D:/2026/prompts/styleD_v9_4clips.md，首尾帧源自 D:/2026/style_d/V9_全新绘制/送审22帧/ 与 D:/2026/style_d/v6/kling_16x9/（v9_10 与 v9_22 为单首帧无尾帧，严格省略 tail_image）。
- 本批初始余额 124.0，各条提交前实测余额：124.0 → 112.0 → 100.0 → 88.0，批次收尾实测余额 72.0。本批四条回执 creditsConsumed 合计 52.0，预期扣费 52.0，差额 0。
- 无水印文件均由宿主机 Python 取自 urlWithoutWatermark。视频流按总帧数与帧率计算，每条比标称多 1 帧。音轨按 mp4a 确认 AAC-LC。
- 临时目录已删除，`Test-Path -LiteralPath 'D:\2026\tmp_v9_b2'` 返回 False。

## 1. v9_06 · 小肥鱼扑怀贴贴② + GLM 抄盒狂奔（3s）

- 提示词源文件第 1 节 text 代码块，618 字符（含内部换行）。
- 首帧 06_伸手接住小鱼.png，尾帧 v6_06_tail.png。
- 提交前余额 124.0，creditsConsumed=12.0。
- generationId Afcj0J604yLnvhY7pDp70RUGauDqpYG-6cZHQfKAQYju6MoGKgxqQ4SQT1rplp1y_Q7DqNnG
- 状态 QUEUING → COMPLETED
- 服务端创建 2026-12-31T22:53:35.559+08:00，完成 2026-12-31T22:58:30.764+08:00
- 完成态 workRef AYFfCQOOzPqLaPhXoYGWKlRYaJezgXz7hwLbLb5negT0bsYGSYDwkxU6eTmmPmmRlYO4EQbT
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日22:58前操作。
- 输出 D:/2026/videos/styleD_v9_06.mp4
- 落盘 3043665 字节，前 12 字节 ftyp 通过。
- SHA-256 92d2b7a81500f4ef5e720c98c66eacef5a37a674014401acaf3c08b523bd8f19
- 视频 848×480，24 fps，逐帧解码 73/73 通过（bad=0），3.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道（stereo）。

## 2. v9_10 · 小肥鱼憋大招泄气冒白烟 → 闻高空链响仰望天空（3s）

- 提示词源文件第 2 节 text 代码块，663 字符（含内部换行）。
- 首帧 10_小鱼仰视.png，严格省略 tail_image。
- 提交前余额 112.0，creditsConsumed=12.0。
- generationId AR97GXDlQnwRAsPOsOBNpKZ8ipqTWNe3jlINRH18TK3j6nZdZsMXprY7bjMs2Ix_KcfcrITi
- 状态 QUEUING → COMPLETED
- 服务端创建 2026-12-31T22:55:29.219+08:00，完成 2026-12-31T22:57:01.482+08:00
- 完成态 workRef Af1PecWLOgqOohquAcVlhn_iGI4Hp-amYCu3t3pzEMJbCMij79sb7HvZSeN72S4WHkWEG0fm
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日22:57前操作。
- 输出 D:/2026/videos/styleD_v9_10.mp4
- 落盘 2119706 字节，前 12 字节 ftyp 通过。
- SHA-256 90889e294dea310380c90327070cce10c2103ddefc181979bcd1bcb6197248fa
- 视频 848×480，24 fps，逐帧解码 73/73 通过（bad=0），3.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道（stereo）。

## 3. v9_21 · 晶片入掌柔亮 → 地平线透晨光 → 扶臂起身（3s）

- 提示词源文件第 3 节 text 代码块，750 字符（含内部换行）。
- 首帧 20_晶片入掌.png，尾帧 21_扶臂起身.png。
- 提交前余额 100.0，creditsConsumed=12.0。
- generationId AVnvjK6_NHs-gH0Hp0vjDKKii2_v1hCnE72Ar_Gymj9OsbvpCHV36rSAvnzlmsW6cRyICENo
- 状态 QUEUING → COMPLETED
- 服务端创建 2026-12-31T22:57:13.423+08:00，完成 2026-12-31T23:02:04.728+08:00
- 完成态 workRef ATv-LoFeyNb3O_S1WFOvRx2whRpuUqCyohlNESjRh_48zq6J6uq0QUsxpJUaK-NwKuzAdOHb
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日23:02前操作。
- 输出 D:/2026/videos/styleD_v9_21.mp4
- 落盘 3598899 字节，前 12 字节 ftyp 通过。
- SHA-256 2f0f8e30d80f62be2a846cf44f86b10fad04b8707e7c08acefdc9984cd5b0f21
- 视频 848×480，24 fps，逐帧解码 73/73 通过（bad=0），3.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道（stereo）。

## 4. v9_22 · 2027 清澈朝阳大结局：九人修正背影并肩迈步迎日出谢幕（4s）

- 提示词源文件第 4 节 text 代码块，846 字符（含内部换行）。
- 首帧 22_九人背影_v2.png，严格省略 tail_image。
- 提交前余额 88.0，creditsConsumed=16.0。
- generationId AV4RlTocpg0DdVzthLxircb_sjFD8H1EcB1K1PUlI6h5lMGCfjPbpTtr-ATLnoZfCsNFvERu
- 状态 QUEUING → RUNNING → COMPLETED
- 服务端创建 2026-12-31T22:59:27.259+08:00，完成 2026-12-31T23:05:03.748+08:00
- 完成态 workRef Aa6RBuFWmkQYtqgBW0gjXlppkc8oGB3oBnXqzBgXcnc3Qg71jgWHAuqkLij83-8IQWEdyW1-
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日23:05前操作。
- 输出 D:/2026/videos/styleD_v9_22.mp4
- 落盘 4504076 字节，前 12 字节 ftyp 通过。
- SHA-256 41d9d80a797607572903cb1e991e01a187532355cb025f0c9cfe8818f947ec47
- 视频 848×480，24 fps，逐帧解码 97/97 通过（bad=0），4.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道（stereo）。
