# 《破界·诸神混战》V12 Batch 1（V12-16 红线急停 3s 新镜头）

- 记录时间 2027-01-01T15:20:00+08:00，所有时间均为北京时间。
- 接口与参数：`mcp__kling_ai__image_to_video`，`model="kling-video-v4_5_preview"`，`resolution="480p"`，`aspect_ratio="16:9"`，`imageCount=1`，`duration=3`。首尾双帧控制，严格传入 `first_image` 与 `tail_image`。单次严格提交（零重试、零 429、零队列限制、零重复扣费）。
- 提示词源文件：`D:/2026/prompts/styleD_v12_redline_punch.md`（逐字提取 `text` 代码块原文，一字不改）。
- 画面源文件：
  - `v12_16` 首帧：`D:/2026/style_d/v12/kling_16x9/v12_16_first.png`（1920×1080，上下 138px 纯黑边）
  - `v12_16` 尾帧：`D:/2026/style_d/V9_全新绘制/送审22帧/17_红墙急停.png`（1920×1080，上下 138px 纯黑边）
- 灵感值账本核对：
  - 本批提交前实测余额：**1,484.0**
  - `v12_16` 回执 `creditsConsumed`：**12.0**
  - 预期扣费：12.0
  - 批次收尾实测余额：**1,472.0**（账实完全相符）。
- 视频核验说明：无水印 MP4 文件由宿主机 Python 直接取自 `urlWithoutWatermark`。经 OpenCV 逐帧解码全量通过（**73/73 帧，bad=0**），ffmpeg 确认画面严格为 848×480 @ 24.0 fps，音频流严格包含 AAC-LC 立体声（stereo 44100Hz 128kbps），内置 2.39:1 纯黑上下电影遮幅。
- 临时目录清理：专属临时目录 `D:\2026\tmp_v12_b1\` 已彻底删除，`Test-Path 'D:\2026\tmp_v12_b1'` 确认为 False。

---

## 1. v12_16 · 龙娘俯冲出拳与垂直红墙瞬间急停（3s 首尾双帧控制）

- 提示词源文件：`D:/2026/prompts/styleD_v12_redline_punch.md`
- 首帧：`v12_16_first.png`（1920×1080，上下各 138px 纯黑边）
- 尾帧：`17_红墙急停.png`（1920×1080，上下各 138px 纯黑边）
- 提交前余额：1484.0，`creditsConsumed`：12.0
- `generationId`：`AfL1E8W6Nt6qv-5D17IlI0U8zLvpEmqm3YlKwRU3-eDwGMH836EpuJ0uGokmfS3TvSTYg8X8`
- 状态：QUEUING → RUNNING → COMPLETED
- 输出路径：`D:/2026/videos/styleD_v12_16.mp4`
- 文件大小：2,613,497 字节（2.49 MB），前 12 字节包含 `ftyp` 头。
- SHA-256：`3d36810f515e48b72fbd7295b67682f5e493697a1181579065e07dbd8303b271`
- 视频流：h264 (Main) (avc1), yuv420p, 848×480, 24.0 fps, 逐帧解码 73/73 全部通过（**bad=0**），时长 3.04s。
- 音频流：AAC (LC) (mp4a), 44100 Hz, stereo, 128 kb/s。
- 画面与动势特征：
  - 构图严格保持 16:9 内置 2.39:1 纯黑上下电影遮幅；
  - 白龙娘双角膜翼，从万米云层加速俯冲追击，镜头跟随下压；
  - 尾部精准截停在垂直红墙前，右拳与红墙完美对齐，惯性雪尘向前弥漫，与送审帧 17 形成 100% 严密定格闭环。
