# 《破界·诸神混战》V6 Batch 1（V6-01..04）

- taskTraceId 0b5854b1-f4c5-4edb-91ed-70e93325ecb9
- 记录时间 2026-12-31T14:21:30.444+08:00，所有时间均为北京时间。
- image_to_video，model=kling-video-v4_5_preview，resolution=480p，aspect_ratio=16:9，imageCount=1。四条按序串行各提交一次（每条间隔 >= 15s，零重试、零 429、零队列限制）。
- 提示词源文件 D:/2026/prompts/styleD_v6_8clips.md，新帧目录 D:/2026/style_d/v6/kling_16x9/（v6_01 尾帧复用 D:/2026/style_d/v4/kling_16x9/v4_04_doubao_flee.png；v6_03 为单首帧无尾帧，严格省略 tail_image）。
- 本批初始余额 180.0，各条提交前实测余额：180.0 → 156.0 → 132.0 → 100.0，批次收尾实测余额 68.0（注：期间与 Batch 2 并发共享同一账户，总减少 112.0 = 本批 56.0 + Batch 2 56.0）。本批四条回执 creditsConsumed 合计 56.0，预期扣费 56.0，差额 0。
- 无水印文件均由宿主机 Python 取自 urlWithoutWatermark。视频流按总帧数与帧率计算，每条比标称多 1 帧。音轨按 soun / stsd / mp4a / esds 确认 AAC-LC，时长按 stts 与 mdhd 计算。
- 临时目录已删除，`Test-Path -LiteralPath 'D:\2026\tmp_v6_b1'` 返回 False。

## 1. v6_01_doubao_shock（3s）

- 提示词源文件第 1 节 text 代码块，725 字符（含内部换行）。
- 首帧 v6_01_start.png，尾帧 D:/2026/style_d/v4/kling_16x9/v4_04_doubao_flee.png。
- 提交前余额 180.0，creditsConsumed=12.0。
- generationId AZtVTMqTlFcmSOvcK2FfHVl3Z137ZWeYQw2ho-2jfgTCweX_26NxU-MEDWlfEpG7Cv_iGWbT
- 状态 QUEUING → COMPLETED
- 服务端创建 2026-12-31T14:12:04.814+08:00，完成 2026-12-31T14:13:50.987+08:00
- 渲染中 workRef 首次查询已完成，未观测到
- 完成态 workRef Aa4nMcy0mugmK9ppNNOVMURdvxIWZDSRSbjUNGrIFn-u9PeeEMdm6vjaV1OyW-wL9et1FeVL
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日14:13前操作。
- 输出 D:/2026/videos/styleD_v6_01_doubao_shock_3s.mp4
- 落盘 3809835 字节，前 12 字节 ftyp 通过。
- SHA-256 cd0439a5afc47cc778c43750a654062be21624112879f21f0d6c3553256b6282
- 视频 848×480，24 fps，逐帧解码 73/73 通过（bad=0），3.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道，stsz 133 包，stts 3.088118 秒 / mdhd 3.088118 秒。

## 2. v6_02_ds_knocked_box（3s）

- 提示词源文件第 2 节 text 代码块，704 字符（含内部换行）。
- 首帧 v6_02_start.png，尾帧 v6_02_tail.png。
- 提交前余额 156.0，creditsConsumed=12.0。
- generationId AUPJUFH51vi21hBPwL5P_BWs1v37i_NUHhjQS118nnrgy-qDl_wKao1prXXicPpmI00iaL2P
- 状态 QUEUING → COMPLETED
- 服务端创建 2026-12-31T14:13:56.207+08:00，完成 2026-12-31T14:16:14.548+08:00
- 渲染中 workRef 首次查询已完成，未观测到
- 完成态 workRef ATTsEt0ucNpwIEfZ3SW_QZf5PF6Jogdw3skDKpl0jJTddiH9O83hWgIUWcGig5AQyaB9JVH_
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日14:16前操作。
- 输出 D:/2026/videos/styleD_v6_02_ds_knocked_box_3s.mp4
- 落盘 2757298 字节，前 12 字节 ftyp 通过。
- SHA-256 a27d7be505708a25148903c3314249d1ba66580d671349bed9b41d29533f627d
- 视频 848×480，24 fps，逐帧解码 73/73 通过（bad=0），3.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道，stsz 133 包，stts 3.088118 秒 / mdhd 3.088118 秒。

## 3. v6_03_chibi_ds_audience（4s）

- 提示词源文件第 3 节 text 代码块，1105 字符（含内部换行）。
- 首帧 v6_03_chibi_ds_audience.png，严格省略 tail_image。
- 提交前余额 132.0，creditsConsumed=16.0。
- generationId AcUhiZ4Dx2M3zqN80LbKjE_a8-NtcqNwN6aA9A7icRJz7fVakRhO5YvnwhaktuEjznQNAbdP
- 状态 QUEUING → COMPLETED
- 服务端创建 2026-12-31T14:15:41.242+08:00，完成 2026-12-31T14:18:18.558+08:00
- 渲染中 workRef 首次查询已完成，未观测到
- 完成态 workRef AUeOQ-tNT3lFyXRUEvwpg2DE6CdHsBnX0YNLh0dvfEVWMikJOjNTZODBqSi8aBhbg0NmAH-M
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日14:18前操作。
- 输出 D:/2026/videos/styleD_v6_03_chibi_ds_audience_4s.mp4
- 落盘 4857412 字节，前 12 字节 ftyp 通过。
- SHA-256 516768ea87498069dc7c0cf2188fddd4d1bf0d2aac90242633067327c3fd9d65
- 视频 848×480，24 fps，逐帧解码 97/97 通过（bad=0），4.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道，stsz 176 包，stts 4.086712 秒 / mdhd 4.086712 秒。

## 4. v6_04_gpt_aerial_punch（4s）

- 提示词源文件第 4 节 text 代码块，884 字符（含内部换行）。
- 首帧 v6_04_gpt_aerial_punch.png，尾帧 v6_04_tail.png。
- 提交前余额 100.0，creditsConsumed=16.0。
- generationId AXvk8NsCLrMUGJIYK-dUOsuvfPYOqmrmZY50UT0vDi-BeNUchEvjeqG42i9-826vLns4Ooz3
- 状态 QUEUING → RUNNING → COMPLETED
- 服务端创建 2026-12-31T14:17:31.947+08:00，完成 2026-12-31T14:19:59.839+08:00
- 渲染中 workRef Afh_OQzgQCzvQNjRcARlGafq58HVcXzuU1IzfWWIQWWRoFledtK7CNMjOtNaLfpIf7gSEPdk
- 完成态 workRef AWbJPAdRY_baLFOAt6-pkfB_4sd8LF1jp8xM-d-omuXDEw-zPEuwcaIk7SGwG8oKspiuqZy3
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日14:19前操作。
- 输出 D:/2026/videos/styleD_v6_04_gpt_aerial_punch_4s.mp4
- 落盘 5178188 字节，前 12 字节 ftyp 通过。
- SHA-256 0aaced98aea214270b0fefbf0e8eec97b7ebdbf0359f169e65889c75b465fe78
- 视频 848×480，24 fps，逐帧解码 97/97 通过（bad=0），4.041667 秒。
- 音轨 AAC（mp4a，esds=通过），44100 Hz，2 声道，stsz 176 包，stts 4.086712 秒 / mdhd 4.086712 秒。
