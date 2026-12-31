# 《破界·诸神混战》V4 Batch 1（V4-01..04）

- taskTraceId 21dd242a-a646-4029-8d6d-9003a2018f0a
- 记录时间 2026-12-31T11:27:37.261+08:00，所有时间均为北京时间。
- image_to_video，model=kling-video-v4_5_preview，resolution=480p，aspect_ratio=16:9，imageCount=1。四条按序串行各提交一次（零重试、零 429、零队列限制）。
- 提示词源文件 D:/2026/prompts/styleD_v4_16clips.md，新帧目录 D:/2026/style_d/v4/kling_16x9/（v4_02 尾帧复用 D:/2026/style_d/kling_16x9/shot_fix_03_qwen_clash.png）。
- 本批初始余额 404.0，各条提交前实测余额：404.0 → 376.0 → 364.0 → 340.0，批次收尾实测余额 296.0（注：期间与 Batch 2 并发共享同一账户，总减少 108.0 = 本批 52.0 + Batch 2 56.0）。本批四条回执 creditsConsumed 合计 52.0，预期扣费 52.0，差额 0。
- 无水印文件均由宿主机 Python 取自 urlWithoutWatermark。视频流按总帧数与帧率计算，每条比标称多 1 帧。音轨按 soun / stsd / mp4a / esds 确认 AAC-LC，时长按 stts 与 mdhd 计算。
- 临时目录已删除，`Test-Path -LiteralPath 'D:\2026\tmp_v4_b1'` 返回 False。

## 1. v4_01_badge_gate（3s）

- 提示词源文件第 1 节 text 代码块，673 字符（含内部换行）。
- 首帧 v4_01_badge_start.png，尾帧 v4_01_tail.png。
- 提交前余额 404.0，creditsConsumed=12.0。
- generationId AdW_-4Z9Cher1TwLBd_N5aBOuihpe2xkzMcH2y1KOwcYahgfI189Y27n9TQFWYsUEumv7KnU
- 状态 QUEUING → COMPLETED
- 服务端创建 2026-12-31T11:18:58.213+08:00，完成 2026-12-31T11:20:44.084+08:00
- 渲染中 workRef 首次查询已完成，未观测到
- 完成态 workRef AYvFUx1FD8JhxEPsOKuPXfplK1vZBz9f1f3Kap2BuAekRpMRRwD6fT3M69bur4CIUsLQ7CRo
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日11:20前操作。
- 输出 D:/2026/videos/styleD_v4_01_badge_gate_3s.mp4
- 落盘 2354865 字节，前 12 字节 ftyp 通过。
- SHA-256 0840928f720a1b7939c1fccd952b59358d57f6cb86dbe497d53db046917112c9
- 视频 848×480，24 fps，逐帧解码 73/73 通过（bad=0），3.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道，stsz 133 包，stts 3.088118 秒 / mdhd 3.088118 秒。

## 2. v4_02_gem_gpt_qwen（3s）

- 提示词源文件第 2 节 text 代码块，722 字符（含内部换行）。
- 首帧 v4_02_start.png，尾帧 D:/2026/style_d/kling_16x9/shot_fix_03_qwen_clash.png。
- 提交前余额 376.0，creditsConsumed=12.0。
- generationId Aeq3WaaFwtw9oflZDyobougv_LclrWx9JdxZfjgP2pogBAqsSzWmpCm2aN-14mvcX0SihmNQ
- 状态 QUEUING → COMPLETED
- 服务端创建 2026-12-31T11:20:13.018+08:00，完成 2026-12-31T11:22:18.869+08:00
- 渲染中 workRef 首次查询已完成，未观测到
- 完成态 workRef ARjRYKGU7UnHDtk0H-9h2l4BTlZKZ_QC2Dox_Vbyze1-OqXiamgFMtjnPL-WbuFPZr6AfrkW
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日11:22前操作。
- 输出 D:/2026/videos/styleD_v4_02_gem_gpt_qwen_3s.mp4
- 落盘 3337325 字节，前 12 字节 ftyp 通过。
- SHA-256 dcab5afe5651bf2b3c5f5f53ea3ad05092c7348231a615c8cbae8685bb27127c
- 视频 848×480，24 fps，逐帧解码 73/73 通过（bad=0），3.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道，stsz 133 包，stts 3.088118 秒 / mdhd 3.088118 秒。

## 3. v4_03_ds_leap_sea（3s）

- 提示词源文件第 3 节 text 代码块，637 字符（含内部换行）。
- 首帧 v4_03_start.png，尾帧 v4_03_ds_leap_tail.png。
- 提交前余额 364.0，creditsConsumed=12.0。
- generationId AbfcpNf8XU5inI3gX0ctQt6948DHN5G_ZDk7MSiNxEiUHPfh6PfeXZGE6VnEmxLgUIV1cB-B
- 状态 QUEUING → COMPLETED
- 服务端创建 2026-12-31T11:21:22.486+08:00，完成 2026-12-31T11:23:24.288+08:00
- 渲染中 workRef 首次查询已完成，未观测到
- 完成态 workRef AUYN3DBQGVvnFBmCsJl4sR7LjaA6B52b1CGoKnQoVUJObVT88bYEs_DZqb-gFcXdEV_0K3pd
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日11:23前操作。
- 输出 D:/2026/videos/styleD_v4_03_ds_leap_sea_3s.mp4
- 落盘 3304154 字节，前 12 字节 ftyp 通过。
- SHA-256 d770f3d23cc65faff1d0926ce5b0bdf85bde54c0b85e181027413edcdf9d58d0
- 视频 848×480，24 fps，逐帧解码 73/73 通过（bad=0），3.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道，stsz 133 包，stts 3.088118 秒 / mdhd 3.088118 秒。

## 4. v4_04_doubao_flee（4s）

- 提示词源文件第 4 节 text 代码块，795 字符（含内部换行）。
- 首帧 v4_04_doubao_flee.png，严格省略 tail_image。
- 提交前余额 340.0，creditsConsumed=16.0。
- generationId AS8BOC_uapf91TVES2CEv2JMa4kQmtaRuf85kG4ztJUK3f4B34TOULparx_9jVVjB4pwxwrI
- 状态 QUEUING → RUNNING → RUNNING → COMPLETED
- 服务端创建 2026-12-31T11:22:42.009+08:00，完成 2026-12-31T11:25:14.025+08:00
- 渲染中 workRef ATYz2zlulGFWRYK_iCl-ug35d4Gfuem1ZqLIiguy5FHJGOhn28y0vHRdzgwqDv-Ka9zwAi4m、ARXYLdl1FGLv6BVv5TQF5cC8QV5D_vQKViEtDhBVfxpDQuwU9WHEhuAmD-5q56A5zCnYBD-3
- 完成态 workRef Ac2r3KAbwC2r-NfAhQbnQvSvYJ-uT_g-UFGGVeO47a0qvrGJDvgDmZjDTawXE5afixCF_4qB
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日11:25前操作。
- 输出 D:/2026/videos/styleD_v4_04_doubao_flee_4s.mp4
- 落盘 4145842 字节，前 12 字节 ftyp 通过。
- SHA-256 bec469795ce37caf2ba47b9ccf3b12688c1caee3777454217d895cc428cde3f1
- 视频 848×480，24 fps，逐帧解码 97/97 通过（bad=0），4.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道，stsz 176 包，stts 4.086712 秒 / mdhd 4.086712 秒。
