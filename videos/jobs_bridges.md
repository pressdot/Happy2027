# 《破界·诸神混战》V3.5 风格 D 因果桥接样片记录

taskTraceId `01a2c7c6-0217-73ab-885e-d4327c8005e2`

模型 kling-video-v4_5_preview，resolution=480p，aspect_ratio=16:9，imageCount=1。时间为北京时间（+08:00）。

## 执行中止

桥接 1 首帧上传时 Python requests 抛出 ConnectionError，未取得可校验的资源地址。上传结果未知，立即停止，未重试。生成调用 0 次，余额查询 0 次，起始、逐条及最终余额均未实测。预计消耗合计 56，实际余额差额未知。

提示词来源 `D:\2026\prompts\styleD_bridges_causality_v3.5.md`，字符数含内部换行。8 张输入图均已解码，1920×1080。

## bridge_01_to_02

- 桥接 1，566 字符，duration=3，预计 12 灵感值。
- 首帧 `bridge_01_02_start.png`，尾帧 `bridge_01_02_tail.png`。
- 状态为首帧上传连接异常，未提交。
- 计划输出 `D:\2026\videos\styleD_bridge_01_02_3s.mp4`，未生成。

## bridge_03_to_04

- 桥接 2，780 字符，duration=4，预计 16 灵感值。
- 首帧 `bridge_03_04_start.png`，尾帧 `shot_p04_egg_fable_grok_kimi.png`。
- 状态为未开始，未提交。
- 计划输出 `D:\2026\videos\styleD_bridge_03_04_4s.mp4`，未生成。

## bridge_04_to_05

- 桥接 3，752 字符，duration=4，预计 16 灵感值。
- 首帧 `bridge_04_05_start.png`，尾帧 `shot_p05_chibi_glm_blackout.png`。
- 状态为未开始，未提交。
- 计划输出 `D:\2026\videos\styleD_bridge_04_05_4s.mp4`，未生成。

## bridge_06_to_07

- 桥接 4，735 字符，duration=3，预计 12 灵感值。
- 首帧 `bridge_06_07_start.png`，尾帧 `shot_p07_redline_dawn.png`。
- 状态为未开始，未提交。
- 计划输出 `D:\2026\videos\styleD_bridge_06_07_3s.mp4`，未生成。

四条均无 generationId、workRef、创建或完成时间、creditsConsumed、canUpscaleFinal、isExpired 或操作截止时间。无视频可供字节、ftyp、SHA-256、逐帧解码和音轨校验。

## 2026-12-31 宿主机执行记录

taskTraceId `1a2c7c87-08cc-7b34-86cc-3fa2904e61b2`，中止核对时间 2026-12-31T00:30:38+08:00（北京时间）。

初始余额实测 288 灵感值。生成调用 0 次，本次生成消耗 0，逐条及最终余额未查询。模型及计划路径、首尾帧同上。已核对 `D:\2026\prompts\styleD_bridges_causality_v3.5.md` 桥接 1 至 4 的 text 正文，分别为 566、780、752、735 字符。

- bridge_01_to_02 在 FastCtx 宿主机上传阶段收到 HTTP 200 或 201，解析 JSON 时顶层缺少 url 字段，触发 KeyError。无法确定是哪一帧，未生成地址文件，立即停止，未重试。
- bridge_03_to_04、bridge_04_to_05、bridge_06_to_07 均未开始上传。

四条均未提交，无生成标识、作品引用、服务端时间、计费或升级及过期信息。无 MP4 可校验。已清理本轮临时授权文件，保留 tmp 目录及原提示词。

## 2026-12-31 四条桥接样片全部完成

taskTraceId `01a2c7cc-02c3-7039-8ae2-4645bfed12a7`。北京时间（+08:00）。模型 kling-video-v4_5_preview，480p，16:9，imageCount=1。每条串行提交 1 次，共 4 次。提交回执仅提供 generationId，前三条在下一条提交前只读查询取得 workRef。全数提交后间隔至少 25 秒逐条查询。

实测余额（四次提交前及最终）288 → 276 → 260 → 244 → 232。合计 creditsConsumed 56，余额减少 56，差异 0。下列余额差额取相邻两次实测值。

提示词与原稿正文一致。均取无水印版本，下载内容与落盘文件逐字节比对通过。音轨按 soun、stsd、stsz 解析。

### bridge_01_to_02

- 首帧 `bridge_01_02_start.png`，尾帧 `bridge_01_02_tail.png`，566 字符，duration=3。
- generationId `ARNOhtIbeeqKPVyW3-J41jmLlECaqJAw93UX8N5UJjk00E5Qp8FQuPQniejRmx1mVHDQUgvd`
- workRef（完成）`ARapfTQeUjqT3V7AoHrtNYOlrGRPlXf2zaaUSeYYQSjIdxi9Ne2kffJf7iY1C4jurIE7oLdy`
- workRef（渲染中）`ARIp3gM2HscXjYtrQgt2wDeQ-h7Cr6422o2PzeRYa3FevOs2gMhsc7cBv2CQF__FNm3qYjqA`
- QUEUING → RUNNING → COMPLETED。创建 2026-12-31T00:34:32.020+08:00，完成 2026-12-31T00:36:23.416+08:00。
- creditsConsumed 12，余额 288 → 276，减少 12。
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日00:36前操作。
- `D:\2026\videos\styleD_bridge_01_02_3s.mp4`
- 下载 2782107 字节，落盘 2782107 字节，ftyp 通过。SHA-256 `71f163494ebb8b975b4b55ab67ea4637d1de4384a9efedadfa248aac03e9ce0b`
- OpenCV 848×480，24 FPS，成功解码 73/73 帧，折算 3.041667 秒。mp4a，2 声道，44100 Hz，133 包。

### bridge_03_to_04

- 首帧 `bridge_03_04_start.png`，尾帧 `shot_p04_egg_fable_grok_kimi.png`，780 字符，duration=4。
- generationId `AWHzHUDSq_qeAWGwhv4btoRSNghRMgu_a_j2WpwRLrDV56qusMPYXhwPaXtc6_s0rmxq0oMM`
- workRef（完成）`AfnbZhnjnfTQQPu70iEpZIL5pLryt7aBBZabwuwvflhkaa3GUkqTD21soYUsNSrsRetEuZYN`
- workRef（渲染中）`AQZEBQ4CxEsTK588d0gd2kEET24syJ728gT8zevcey82JCRtfJ3Aq7xikv8pWIU3YyUS6Vt-`
- QUEUING → RUNNING → COMPLETED。创建 2026-12-31T00:36:05.316+08:00，完成 2026-12-31T00:39:12.553+08:00。
- creditsConsumed 16，余额 276 → 260，减少 16。
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日00:39前操作。
- `D:\2026\videos\styleD_bridge_03_04_4s.mp4`
- 下载 3436416 字节，落盘 3436416 字节，ftyp 通过。SHA-256 `a80d4701dad79ff5af59dc811f59923cc12a4bbbcaf910944a623e859665a256`
- OpenCV 848×480，24 FPS，成功解码 97/97 帧，折算 4.041667 秒。mp4a，2 声道，44100 Hz，176 包。

### bridge_04_to_05

- 首帧 `bridge_04_05_start.png`，尾帧 `shot_p05_chibi_glm_blackout.png`，752 字符，duration=4。
- generationId `AdCAtKcyQFiqTBeccOL7-V2bYRhOCPT1FCKIqVC-KKqcpxYW3xQVJ0SO9G8PnM9tNWI9Muv8`
- workRef（完成）`ASHL96MIHS0HObKXpcm5TdMjAJxgwVWE2rV33kmJ9g0mPmpST_y1PDWS-ApyQtS5cnpT08MB`
- workRef（渲染中）`AeCR-Znpld3BJCvc1EPvWWmKVvybjr6L9livJJdwc2c0PFgYd3hf9G5UWyT2dAajRJOyksly`
- QUEUING → RUNNING → COMPLETED。创建 2026-12-31T00:37:28.217+08:00，完成 2026-12-31T00:40:31.536+08:00。
- creditsConsumed 16，余额 260 → 244，减少 16。
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日00:40前操作。
- `D:\2026\videos\styleD_bridge_04_05_4s.mp4`
- 下载 3189067 字节，落盘 3189067 字节，ftyp 通过。SHA-256 `e035284b9ea77e33551bcff140e05b9ca0095f89c164afdd28ceeeead7f5a0c9`
- OpenCV 848×480，24 FPS，成功解码 97/97 帧，折算 4.041667 秒。mp4a，2 声道，44100 Hz，176 包。

### bridge_06_to_07

- 首帧 `bridge_06_07_start.png`，尾帧 `shot_p07_redline_dawn.png`，735 字符，duration=3。
- generationId `AVuycv-XvhjvTqVLwo8eYHRqv6jSJrNgIOq0bVOD_O3s6H8YNO0pOGQ1xSWd5T-oxABftzaA`
- workRef（完成）`AUgYQ4n01WIp9jj1hZzZZO7WL_m4CGVCjSeSWJcti9D1IZuaW5Ju5WF0b72-V7plJJRURbZo`
- QUEUING → COMPLETED。创建 2026-12-31T00:38:53.226+08:00，完成 2026-12-31T00:41:13.432+08:00。
- creditsConsumed 12，余额 244 → 232，减少 12。
- canUpscaleFinal=true，isExpired=false。样片可在14天内生成正片，请在2027年01月14日00:41前操作。
- `D:\2026\videos\styleD_bridge_06_07_3s.mp4`
- 下载 3419684 字节，落盘 3419684 字节，ftyp 通过。SHA-256 `87f722220575843c20b09a60e19c6995933ad384908eea59f627e52ed46b8dc6`
- OpenCV 848×480，24 FPS，成功解码 73/73 帧，折算 3.041667 秒。mp4a，2 声道，44100 Hz，133 包。
