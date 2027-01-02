# 《破界·诸神混战》V14 Batch 1（新镜 A · 原版画风俯视急停 & 新镜 B · 首尾帧桥接和解）

- 记录时间：2027-01-01T19:15:00+08:00（北京时间）
- 接口与参数：`mcp__kling_ai__image_to_video`，`model="kling-video-v4_5_preview"`，`resolution="480p"`，`aspect_ratio="16:9"`，`imageCount=1`，`duration=3`。单次严格提交（零重试、零 429、零队列限制、零重复扣费）。
- 灵感值账本核对：
  - Batch 1 启动前实测余额：**98.0**
  - 新镜 A（v14_16A）回执 `creditsConsumed`：**12.0**（扣费后余 86.0）
  - 新镜 B（v14_18B）回执 `creditsConsumed`：**12.0**（扣费后余 74.0）
  - 批次实测消耗合计：**24.0** 灵感值
  - 批次收尾实测最终余额：**74.0** 灵感值（SSVIP 钻石会员，账实相符，差额为 0）。
- 视频核验说明：无水印 MP4 文件由宿主机 Python 直接取自 `urlWithoutWatermark`。经 OpenCV 逐帧解码全量通过（**bad=0**），ffmpeg 确认画面严格为 848×480 @ 24.0 fps，音频流严格包含 AAC 音轨，内置 2.39:1 纯黑上下电影遮幅。
- 临时目录清理：专属临时目录 `D:\2026\tmp_v14_b1\` 与 `D:\2026\tmp_v14_b2\` 均已彻底安全删除。

---

## 1. v14_16A · 原版画风 50° 俯视落地 → 蓄力出拳 → 红墙前弓步硬急停（3s 单首帧）

- 提示词源文件：`D:/2026/prompts/styleD_v14_overhead_punch.md`
- 首帧：`v14_A_first.png`（1920×1080，上下各 138px 纯黑边）
- 尾帧：无（单首帧生成）
- 提交前余额：98.0，`creditsConsumed`：12.0
- `generationId`：`Aa0p_2tEIPoFCtwaBVvlDuK_fHMWYNlaeAM9VE0nyY1bwJuXMoi0yJrFicMF16Nk8SkKb8kP`
- 状态：QUEUING → RUNNING → COMPLETED
- 输出路径：`D:/2026/videos/styleD_v14_16A.mp4`
- 文件大小：3,446,157 字节（3.29 MB），前 12 字节包含 `ftyp` 头。
- SHA-256：`8d756d4466951560dd48e97e2b25c740d618cb699b412044f1200252b4ce56ad`
- 视频流：h264, yuv420p, 848×480, 24.0 fps, 逐帧解码 73/73 全部通过（**bad=0**），时长 3.04s。
- 音频流：AAC 音轨（立体声）。
- 画面特征：
  - 严格保持 16:9 内置 2.39:1 纯黑上下电影遮幅；
  - 100% 锁死原版浓郁深靛蓝水粉赛璐璐画风与角色全套细节（双弯节纹龙角、大白绳结流苏发饰、白银鳞尾、露肩荷叶宽袖）；
  - 下半身严锁多层荷叶边轻盈连衣长裙，落地蓄力与大跨步冲刺中裙摆向后翻涌展开，清晰露出纤细小腿与白色蝴蝶结高跟短靴，绝非裤子；
  - 50°→35° 高角度动态斜俯视纵深，0 格斗纯侧视、0 趴地、0 超人平飞；
  - 拳锋与雪浪前冲逼近，垂直赤红光墙骤起瞬间双脚深犁雪砖低弓步硬生生刹停定格。

---

## 2. v14_18B · 原版画风首尾帧桥接 · 俯视收拳撤墙 → 跪坐接晶片 → 小肥鱼与原版 Claude 扶肩（3s 首尾帧桥接）

- 提示词源文件：`D:/2026/prompts/styleD_v14_reconcile_B.md`
- 首帧：`v14_B_first.png`（取自 `styleD_v14_16A.mp4` 最终稳定帧，1920×1080，上下各 138px 纯黑边，0 像素无缝衔接）
- 尾帧：`v14_B_last.png`（按原片母带重绘，4 人服饰与画风 100% 锁死，1920×1080，上下各 138px 纯黑边）
- 提交前余额：86.0，`creditsConsumed`：12.0
- `generationId`：`AZng6yoaWfXMq8mfAV9Q5d4rRqT4BnldJkpVdNsJt3MIRUwjlOMGFOYGC0Fn18b5yGzqxZv6`
- 状态：QUEUING → RUNNING → COMPLETED
- 输出路径：`D:/2026/videos/styleD_v14_18B.mp4`
- 文件大小：2,239,112 字节（2.14 MB），前 12 字节包含 `ftyp` 头。
- SHA-256：`574d7cce587f8a352b84f756bb7a9c0ed0a09425c219e6a42ba0a2a11aa5ed62`
- 视频流：h264, yuv420p, 848×480, 24.0 fps, 逐帧解码 73/73 全部通过（**bad=0**），时长 3.04s。
- 音频流：AAC 音轨（立体声）。
- 画面特征：
  - 紧密承接新镜 A 尾帧视角；
  - 白龙娘眼神转柔收拳松指，中央几何红墙自然消散；
  - 优雅单膝转跪坐，宽大长裙摆在雪地上舒展，双手接下天蓝发光晶片；
  - 镜头微拉，左侧小肥鱼与右侧原版红橙太阳花和风宽袖 Claude 温柔搭肩相伴，精准稳稳归位至尾帧画面，温馨和解定格。
