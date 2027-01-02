# 《破界·诸神混战》V10 Batch 1（V10-01、02、04、03 终极补拍）

- taskTraceId `e566a816-39fc-42c8-8d87-6db6a743dbbe`
- 记录时间 2027-01-01T01:16:00+08:00，所有时间均为北京时间。
- 接口与参数：`mcp__kling_ai__image_to_video`，`model="kling-video-v4_5_preview"`，`resolution="480p"`，`aspect_ratio="16:9"`，`imageCount=1`。四条按序串行各提交一次（每条间隔 >= 15s，零重试、零 429、零队列限制、零重复扣费）。
- 提示词源文件：`D:/2026/prompts/styleD_v10_4clips.md`（逐字提取第 1、2、3、4 节各自的 `text` 代码块原文，一字不改）。
- 画面源文件：
  - `v10_01`：首帧 `v10_01_first.png`，尾帧 `v10_01_tail.png`（源自 `D:/2026/style_d/v10/kling_16x9/`）
  - `v10_02`：首帧 `v10_02_first.png`（源自 `D:/2026/style_d/v10/kling_16x9/`），尾帧 `v6_03_chibi_ds_audience.png`（源自 `D:/2026/style_d/v6/kling_16x9/`）
  - `v10_04`：首帧 `v10_04_first.png`（源自 `D:/2026/style_d/v10/kling_16x9/`），单首帧无尾帧，严格省略 `tail_image`
  - `v10_03`：首帧 `20_晶片入掌.png`（源自 `D:/2026/style_d/V9_全新绘制/送审22帧/`），单首帧无尾帧，严格省略 `tail_image`
- 灵感值账本核对：
  - 本批初始实测余额：**72.0**
  - `v10_01` 提交前实测余额：72.0，扣费：12.0
  - `v10_02` 提交前实测余额：60.0，扣费：12.0
  - `v10_04` 提交前实测余额：48.0，扣费：16.0
  - `v10_03` 提交前实测余额：32.0，扣费：16.0
  - 本批四条回执 `creditsConsumed` 合计：**56.0**
  - 批次收尾实测余额：**16.0**，账实完全相符，差额 0。
- 视频核验说明：无水印 MP4 文件均由宿主机 Python 直接取自 `urlWithoutWatermark`。全量 4 条经 OpenCV 逐帧解码全量通过（**bad=0**），ffmpeg 确认画面严格为 848×480 @ 24.0 fps，音频流严格包含 AAC-LC 立体声（stereo 44100Hz）。
- 临时目录清理：专属临时目录 `D:\2026\tmp_v10_b1\` 已彻底删除，`Test-Path -LiteralPath 'D:\2026\tmp_v10_b1'` 确认为 False。

---

## 1. v10_01 · 红黑龙娘深空共鸣 → 俯冲向大地（3s）

- 提示词源文件：`D:/2026/prompts/styleD_v10_4clips.md` 第 1 节 `text` 代码块（559 字符）。
- 首帧：`v10_01_first.png`，尾帧：`v10_01_tail.png`（1920×1080）。
- 提交前余额：72.0，`creditsConsumed`：12.0。
- `generationId`：`AW61jSYfy5KUNtF5PV9JNd-Ed89qGRGd-Kwd-dUYYI5i38pWYXLKTKtD0GhjLw5HOmtYO_ef`
- 状态：QUEUING → COMPLETED
- 输出路径：`D:/2026/videos/styleD_v10_01.mp4`
- 文件大小：3,080,902 字节（2.94 MB），前 12 字节包含 `ftyp` 头。
- SHA-256：`996607d11ee4ce88bdcf85cb4c1ec8f751d3cbbeda8c0cf0ab56c6a59a49bf80`
- 视频流：h264 (Main) (avc1), yuv420p, 848×480, 24.0 fps, 逐帧解码 73/73 全部通过（**bad=0**），时长 3.04s。
- 音频流：AAC (LC) (mp4a), 44100 Hz, stereo, 129 kb/s。

## 2. v10_02 · 双龙娘俯冲迫近 → Q版DeepSeek后仰（3s）

- 提示词源文件：`D:/2026/prompts/styleD_v10_4clips.md` 第 2 节 `text` 代码块（787 字符）。
- 首帧：`v10_02_first.png`，尾帧：`v6_03_chibi_ds_audience.png`（1920×1080）。
- 提交前余额：60.0，`creditsConsumed`：12.0。
- `generationId`：`AYotz_G673dwZLpWdC15uDkqzUEl_MEfLY9vlIxsVvhgedeatVuD2Yj9-n-zdxpSfyOHfhVy`
- 状态：QUEUING → COMPLETED
- 输出路径：`D:/2026/videos/styleD_v10_02.mp4`
- 文件大小：3,423,673 字节（3.27 MB），前 12 字节包含 `ftyp` 头。
- SHA-256：`958e142a38c2506f29b170094c67be9e90b843257ac2fee8cb9ab123332035e1`
- 视频流：h264 (Main) (avc1), yuv420p, 848×480, 24.0 fps, 逐帧解码 73/73 全部通过（**bad=0**），时长 3.04s。
- 音频流：AAC (LC) (mp4a), 44100 Hz, stereo, 129 kb/s。

## 3. v10_04 · 白龙娘高空重拳轰爆猩红大叉与铁链（4s）

- 提示词源文件：`D:/2026/prompts/styleD_v10_4clips.md` 第 3 节 `text` 代码块（943 字符）。
- 首帧：`v10_04_first.png`（1920×1080），单首帧无尾帧，严格省略 `tail_image`。
- 提交前余额：48.0，`creditsConsumed`：16.0。
- `generationId`：`Aetad3SAGLLzZWAllLEUVU-MmsZxtD__THlsXBnGUaWyOxbE-MpIziy0sB1F9jSWckWOhZsP`
- `workRef`：`AQyjU5OCrSQ2k9H_9EiJ_4BUYS2XHp45pjxZd5PXRzAw7l9VmgfQHClQWpVUVhiUguUaxvlF`
- 服务端创建：2027-01-01T01:05:05.014+08:00，完成：2027-01-01T01:13:30.404+08:00
- 状态：QUEUING → COMPLETED
- 输出路径：`D:/2026/videos/styleD_v10_04.mp4`
- 文件大小：5,995,195 字节（5.72 MB），前 12 字节包含 `ftyp` 头。
- SHA-256：`8bda1058b96798114aece0d7c70db74f1078280dbcc3eb9dc023511f86da9bc5`
- 视频流：h264 (Main) (avc1), yuv420p, 848×480, 24.0 fps, 逐帧解码 97/97 全部通过（**bad=0**），时长 4.04s。
- 音频流：AAC (LC) (mp4a), 44100 Hz, stereo, 128 kb/s。

## 4. v10_03 · 晶片入掌融合 → 众神群像向后凝视（4s）

- 提示词源文件：`D:/2026/prompts/styleD_v10_4clips.md` 第 4 节 `text` 代码块（1021 字符）。
- 首帧：`20_晶片入掌.png`（1920×1080），单首帧无尾帧，严格省略 `tail_image`。
- 提交前余额：32.0，`creditsConsumed`：16.0。
- `generationId`：`ARtPCIHRvP2f2-ZjCEr5rGqn74P_1Wbt-lSz7LBi0BMRYRNYmE4R3WJ2JisKBSU3btC5y0-O`
- 状态：QUEUING → COMPLETED
- 输出路径：`D:/2026/videos/styleD_v10_03.mp4`
- 文件大小：5,557,014 字节（5.30 MB），前 12 字节包含 `ftyp` 头。
- SHA-256：`55869b9b1d58688d7e2bdbb15569679da0719ab42fcf7d3169aec54b4163ebc8`
- 视频流：h264 (Main) (avc1), yuv420p, 848×480, 24.0 fps, 逐帧解码 97/97 全部通过（**bad=0**），时长 4.04s。
- 音频流：AAC (LC) (mp4a), 44100 Hz, stereo, 128 kb/s。
