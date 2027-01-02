# 《破界·诸神混战》V13 Batch 1（新镜 A · 俯视落地急停 & 新镜 B · 收拳撤墙和解）

- 记录时间：2027-01-01T17:31:00+08:00（北京时间）
- 接口与参数：`mcp__kling_ai__image_to_video`，`model="kling-video-v4_5_preview"`，`resolution="480p"`，`aspect_ratio="16:9"`，`imageCount=1`，`duration=3`。单首帧控制，严格无尾帧。单次严格提交（零重试、零 429、零队列限制、零重复扣费）。
- 灵感值账本核对：
  - Batch 1 启动前实测余额：**122.0**
  - 新镜 A（v13_16A）回执 `creditsConsumed`：**12.0**（扣费后余 110.0）
  - 新镜 B（v13_18B）回执 `creditsConsumed`：**12.0**（扣费后余 98.0）
  - 批次实测消耗合计：**24.0** 灵感值
  - 批次收尾实测最终余额：**98.0** 灵感值（SSVIP 钻石会员，账实相符，差额为 0）。
- 视频核验说明：无水印 MP4 文件由宿主机 Python 直接取自 `urlWithoutWatermark`。经 OpenCV 逐帧解码全量通过（**bad=0**），ffmpeg 确认画面严格为 848×480 @ 24.0 fps，音频流严格包含 AAC 音轨，内置 2.39:1 纯黑上下电影遮幅。
- 临时目录清理：专属临时目录 `D:\2026\tmp_v13_b1\` 与 `D:\2026\tmp_v13_b2\` 均已彻底安全删除。

---

## 1. v13_16A · 高空 50° 俯视落地 → 蓄力出拳 → 红墙前弓步硬急停（3s 单首帧）

- 提示词源文件：`D:/2026/prompts/styleD_v13_overhead_punch.md`
- 首帧：`v13_A_first.png`（1920×1080，上下各 138px 纯黑边）
- 尾帧：无（单首帧生成）
- 提交前余额：122.0，`creditsConsumed`：12.0
- `generationId`：`AbO-mQWtODPAw-pt9x_gVDxkBdDaTHrG5A2dfWBRf9LK1r6UrNwqBfTWtQBCDina6vW4D78a`
- 状态：QUEUING → RUNNING → COMPLETED
- 输出路径：`D:/2026/videos/styleD_v13_16A.mp4`
- 文件大小：3,562,811 字节（3.40 MB），前 12 字节包含 `ftyp` 头。
- SHA-256：`725132d1f810af899daa59ede99aee6b7520a6017aec1c30dd589d4ad3c6b3f6`
- 视频流：h264, yuv420p, 848×480, 24.0 fps, 逐帧解码 73/73 全部通过（**bad=0**），时长 3.04s。
- 音频流：AAC 音轨（立体声）。
- 画面特征：
  - 构图严格保持 16:9 内置 2.39:1 纯黑上下电影遮幅；
  - 承接首帧约 50° 高空斜俯视视角与雪夜古罗马拱廊，白龙娘与机械小龙虾构图稳定；
  - 动态下压推移，全长 3 秒完整呈现从落地余波到红墙骤起急停。

---

## 2. v13_18B · 立体俯视收拳撤墙 → 单膝半跪接晶片 → 小肥鱼与 Claude 扶肩和解（3s 单首帧）

- 提示词源文件：`D:/2026/prompts/styleD_v13_reconcile_B.md`
- 首帧：`v13_B_first.png`（取自 `styleD_v13_16A.mp4` 最终帧，1920×1080，上下各 138px 纯黑边，0 秒像素级对齐）
- 尾帧：无（单首帧生成）
- 提交前余额：110.0，`creditsConsumed`：12.0
- `generationId`：`AS57R_DFmAguRfbtL9h7DPMtuNeUzPxv3DCLswu6DoCsoK1HdSaccaQPRHNkPT8HVRyQoElm`
- 状态：QUEUING → RUNNING → COMPLETED
- 输出路径：`D:/2026/videos/styleD_v13_18B.mp4`
- 文件大小：2,650,738 字节（2.53 MB），前 12 字节包含 `ftyp` 头。
- SHA-256：`73f87fdf808299d894bf08eb03ec78a4c458e6201b4fa5755e0a93717758843b`
- 视频流：h264, yuv420p, 848×480, 24.0 fps, 逐帧解码 73/73 全部通过（**bad=0**），时长 3.04s。
- 音频流：AAC 音轨（立体声）。
- 画面特征：
  - 紧密承接新镜 A 尾帧视角；
  - 白龙娘眼神转柔收拳松指，中央几何红墙自然消散；
  - 单膝半跪优雅接下天蓝发光晶片，红发 Claude 与小肥鱼自然入画扶肩温馨和解。
