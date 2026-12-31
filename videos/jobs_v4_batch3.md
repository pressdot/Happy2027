# 《破界·诸神混战》V4 Batch 3（V4-09..12）

- taskTraceId d4f29fe4-abd3-4448-9128-88a1ad2b5e19
- 记录时间 2026-12-31T11:41:04.029+08:00，所有时间均为北京时间。
- image_to_video，model=kling-video-v4_5_preview，resolution=480p，aspect_ratio=16:9，imageCount=1。四条按序串行各提交一次（零重试、零队列限制、零 429）。
- 提示词源文件 D:/2026/prompts/styleD_v4_16clips.md，输入帧目录 D:/2026/style_d/v4/kling_16x9/。
- 批前账号总余额 296.0，四次提交前及最终实测余额（与 Batch 4 并发共享同一账户）：284.0 → 272.0 → 240.0 → 228.0 → 180.0 灵感值。本批 3 条回执明确返回 creditsConsumed（12 + 16 + 16 = 44），`v4_11`（3s）提交回执未返回该字段（由 `v4_11` 提交前 240.0 至 `v4_12` 提交前 228.0 差额核实实扣 12.0）；本批合计 56.0 灵感值（预期 56，差额 0）。期间账号总减少 116.0（含并发 Batch 4 预估扣费 60.0）。
- 无水印文件均由宿主机 Python 取自 urlWithoutWatermark。视频流按总帧数与帧率计算，每条比标称多 1 帧，全部 bad=0。音轨按 soun / stsd / mp4a / esds 确认 AAC（44100 Hz，2 声道），时长按 stts 与 mdhd 核对一致。
- 临时目录已删除，`Test-Path -LiteralPath 'D:\2026\tmp_v4_b3'` 返回 False。

## 9. v4_09_ds_shrink_return（3s 首尾帧）

- 提示词源文件第 9 节 text 代码块，677 字符（含内部换行，sha256[:16]=ae5d1636e24ec331）。
- 首帧 D:/2026/style_d/v4/kling_16x9/v4_09_ds_flee_smoke.png，尾帧 D:/2026/style_d/v4/kling_16x9/v4_09_chibi_return_tail.png。
- 提交前余额 284.0，creditsConsumed=12。
- generationId AYXH0yP-tdNvmKp6hv5_m6S8q40mUteBNW4WZyz_dDj4dawnXIc4WnEB5fET8wGBzRt2TbMI
- 状态 QUEUING → RUNNING → RUNNING → COMPLETED
- 本地提交 2026-12-31T11:34:53.339+08:00，服务端创建 2026-12-31T11:34:58.812+08:00，完成 2026-12-31T11:39:23.086+08:00
- 渲染中 workRef AQFBRq6ADl4sQJohuMSosPLhc55mY6FbKiIW3zkwLPoLgTWU3GpCD3MWg4GPEjNUAHzRR8ju、AXIjcejdefqGylEZc34-HqaNK1XL9-AfDuo9UGLsJcpWPzkIE8g6zPyTvmHUgWpdREe5W7lL
- 完成态 workRef AfmP556ZoFb9-o9STcRcr3-U7KoZlZ3M7uIbsBytJQFX69QD25qi4PQJpAFk_9-I_FTm8fYQ
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日11:39前操作。
- 输出 D:/2026/videos/styleD_v4_09_ds_shrink_return_3s.mp4
- 下载与落盘均为 2967032 字节，前 12 字节 ftyp 通过。
- SHA-256 b1ebc227659a7b1cd13df6a52335f2fd5fdebd0bcd4a6b58452ab21b4206c0be
- 视频 848×480，24 fps，逐帧解码 73/73 通过（bad=0），3.041667 秒。
- 音轨 AAC（mp4a / esds），44100 Hz，2 声道，stsz 133 包，stts 3.088118 秒 / mdhd 3.088118 秒。

## 10. v4_10_terra_claude（4s 首尾帧）

- 提示词源文件第 10 节 text 代码块，783 字符（含内部换行，sha256[:16]=7933b67c27327cf8）。
- 首帧 D:/2026/style_d/v4/kling_16x9/v4_10_start.png，尾帧 D:/2026/style_d/v4/kling_16x9/v4_10_terra_claude_tail.png。
- 提交前余额 272.0，creditsConsumed=16。
- generationId AbelD_htojbVFG5vuCpF00pVuuetjn55iSHVRrrdfRzOE3mOUDqXpxvAHm7klnTRnY_5qVQJ
- 状态 QUEUING → RUNNING → COMPLETED
- 本地提交 2026-12-31T11:35:27.829+08:00，服务端创建 2026-12-31T11:35:34.840+08:00，完成 2026-12-31T11:38:16.314+08:00
- 渲染中 workRef AQ3Y6GR0ku6JBZGbI1BhYz-v8QiG-7jIkP-wfhHurgsIV4wdMIRsYzBQ0d418tEe7vM_5W2M
- 完成态 workRef Acmy8E90CIzz6FtcxFOQMuv49u9i9-Y0bG9qSpzb21c7136I6HnT67OE_a0UtEezUOXk8i9S
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日11:38前操作。
- 输出 D:/2026/videos/styleD_v4_10_terra_claude_4s.mp4
- 下载与落盘均为 3940534 字节，前 12 字节 ftyp 通过。
- SHA-256 df27bd6c61fe877af9dd49105c6bbc072d22ea7cc420d591162726fb97e8fe4c
- 视频 848×480，24 fps，逐帧解码 97/97 通过（bad=0），4.041667 秒。
- 音轨 AAC（mp4a / esds），44100 Hz，2 声道，stsz 176 包，stts 4.086712 秒 / mdhd 4.086712 秒。

## 11. v4_11_cat_awake（3s 首尾帧）

- 提示词源文件第 11 节 text 代码块，736 字符（含内部换行，sha256[:16]=c66d9b77f042547b）。
- 首帧 D:/2026/style_d/v4/kling_16x9/v4_11_start.png，尾帧 D:/2026/style_d/v4/kling_16x9/v4_11_cat_shock_awake_tail.png。
- 提交前余额 240.0，回执未返回 creditsConsumed 字段（由 240.0 → 228.0 余额差核实实扣 12.0）。
- generationId AS986gRr9h5b3ky9dKEZhO4YfUwqJJG2B41GxtfJnj0dN4gGfcWbW8mOj-WZoUJ2jNqpzXZw
- 状态 QUEUING → COMPLETED
- 本地提交 2026-12-31T11:35:55.737+08:00，服务端创建 2026-12-31T11:36:01.417+08:00，完成 2026-12-31T11:37:35.336+08:00
- 渲染中 workRef 首次查询已完成，未观测到
- 完成态 workRef Aflu7_TY5fnB4VRUnSRixwUHlPrNU8UwttuqDFJED68MpEBz4dWs_4vj_sBroGXvHOCVh8L6
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日11:37前操作。
- 输出 D:/2026/videos/styleD_v4_11_cat_awake_3s.mp4
- 下载与落盘均为 2390330 字节，前 12 字节 ftyp 通过。
- SHA-256 ba1b4f97770f0d2da5e66610e24bb4e138fc0d77e9461bca2be551a3416f041a
- 视频 848×480，24 fps，逐帧解码 73/73 通过（bad=0），3.041667 秒。
- 音轨 AAC（mp4a / esds），44100 Hz，2 声道，stsz 133 包，stts 3.088118 秒 / mdhd 3.088118 秒。

## 12. v4_12_gemini_overload（4s 单首帧）

- 提示词源文件第 12 节 text 代码块，702 字符（含内部换行，sha256[:16]=92345be99ddc0939）。
- 首帧 D:/2026/style_d/v4/kling_16x9/v4_12_gemini_overload.png，严格省略 tail_image。
- 提交前余额 228.0，creditsConsumed=16。
- generationId AR0j-6ybaHEMgIDVYlyQGKtMU2YO1_T7wtYqdbxUedQcnyYyV4DhOlg0WrNJiW6hFhUB1P4R
- 状态 QUEUING → RUNNING → RUNNING → COMPLETED
- 本地提交 2026-12-31T11:36:22.559+08:00，服务端创建 2026-12-31T11:36:27.818+08:00，完成 2026-12-31T11:39:13.480+08:00
- 渲染中 workRef AQ2ZgmFAysrYHh7L0vjRCgYY03ugIQvf_7vR8F4MqrHoQBx3AJQOlxD92z9jimFMSz0Ae7Hi、AbXZo1QP8VlXfo9LSrS4HwYFnAeeb-fF6wJn13zI6jM7AW0zpE6Z47Ft-RGIlfVFf7yC_QB7
- 完成态 workRef AWEXA0qyrtPSRkPd6HJhTnGADAqm4zirUUFo9yQI6hEHIYpyL9lNXTtbtyliaNJtpOkauXhQ
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日11:39前操作。
- 输出 D:/2026/videos/styleD_v4_12_gemini_overload_4s.mp4
- 下载与落盘均为 4387263 字节，前 12 字节 ftyp 通过。
- SHA-256 971273d9f5a8554716857abe31f8eb9f3d9be7df4af4959f1ca9483ac9d9e93b
- 视频 848×480，24 fps，逐帧解码 97/97 通过（bad=0），4.041667 秒。
- 音轨 AAC（mp4a / esds），44100 Hz，2 声道，stsz 176 包，stts 4.086712 秒 / mdhd 4.086712 秒。
