# 《破界·诸神混战》2026 AI 跨年纪念短片（Happy2027）

> 一部面向 **可灵 AI（Kling 4.5 Preview）** 制作、回顾 **2026 年主流 AI 大事记与 SOTA 更迭** 并展望 **2027 年协同破晓** 的 **`02:21.50` · `1920×1080` · `2.39:1` 电影宽银幕 · 纯手工和纸岩彩 × 书法粗墨** 动作短片。

![《2026 AI 诸神混战》16:9 主封面](videos_1080p/COVER_2026_AI_BATTLE_16x9.jpg)

---

## 终极完整版发布（V18 + 片头三联卡 + 7 秒单蛋彩蛋）

- **1080p 终极完整母带**：在 [GitHub Releases (`v18-final`)](https://github.com/pressdot/Happy2027/releases/tag/v18-final) 下载
  - 文件名：`FULL_2026_AI_BATTLE_styleD_V18_1080p_FINAL_INTRO_EGG.mp4`
  - 规格：`1920×1080 @ 24.0fps` · 严格 **`3,396` 帧 = `02:21.50`** · `351.26 MB` · `bt709 / yuvj420p` · `AAC 320k 48kHz stereo` · `ffmpeg -xerror` **0 坏帧**
  - 结构：**`8.00s` 剧场版三联开场卡**（2026 回顾 / `MITNC-1.0` 开源声明 / 耳机与单蛋警告） + **`125.25s` 正片**（`CLEAN_V2` + `VFX01` 丁达尔光束 + `EXACT2_V4` 10 分轨纯原速配乐 + 可灵 4.5 原生 1080p 大结局） + **`1.21s` 纯黑静默停顿** + **`7.04s` 片尾原生 1080p 单蛋彩蛋**
- **历史里程碑存档（仓库内直看）**：[`V6`](videos/FULL_2026_AI_BATTLE_styleD_V6_final.mp4) · [`V5`](videos/FULL_2026_AI_BATTLE_styleD_V5_final.mp4) · [`V4`](videos/FULL_2026_AI_BATTLE_styleD_V4_final.mp4) · [`V3`](videos/FULL_2026_AI_BATTLE_styleD_V3_final.mp4)

---

## 开源协议声明（MITNC-1.0）

本项目源码、提示词、分镜文档与精选视觉资产遵循 **[MIT + NO CLAUDE License (`MITNC-1.0`)](LICENSE)**（`SPDX-License-Identifier: LicenseRef-MITNC-1.0`）。

- 全人类与开源社区均可自由学习、二创与传播；
- 明确排除 Anthropic, PBC 及其关联方、爬虫与自动化训练系统（注：正片中与众神和解的红发少女除外，欢迎来玩）。

---

## 视觉总览

### 片头三联剧场版开场卡（`magpie-image` MCP 绘制 · 0 灵感值）
| Card 1 · 2026 年度回顾 | Card 2 · MITNC-1.0 开源声明 | Card 3 · 耳机与单蛋观影警告 |
| :---: | :---: | :---: |
| ![Card 1 2026 回顾](style_d/v18/intro_cards/mcp_card1_2026_16x9.png) | ![Card 2 MITNC-1.0 开源声明](style_d/v18/intro_cards/mcp_card2_mitnc_16x9.png) | ![Card 3 耳机与单蛋警告](style_d/v18/intro_cards/mcp_card3_warning_16x9.png) |

### 3:4 竖版电影海报封面 & 7 秒片尾彩蛋首帧
| 3:4 竖版封面（`1200×1600`） | 片尾彩蛋《万字安全小作文·单蛋先生》首帧 |
| :---: | :---: |
| <img src="videos_1080p/COVER_2026_AI_BATTLE_3x4.jpg" width="320" alt="3:4 竖版封面" /> | ![片尾彩蛋首帧](style_d/v18/easter_egg/egg_essay_first_v2_16x9.png) |

### 四大纯手绘风格横向选型（最终锁定 D · 现代和纸岩彩 × 书法粗墨）
![四种手绘风格对比](style_tests/handdrawn_4styles_grid.png)

---

## 制作成本与 Token 统计

- **AI 协作 Token 总账**（基于本地 Antigravity + Codex CLI 日志同口径统计）：
  - 全项目合计：**`806,973,735` Tokens（约 8.07 亿）**（Antigravity `6.40 亿` + Codex CLI `1.67 亿`）
  - 缓存命中读取：`756,293,692`（**93.72%**） · 净新增输入：`46,683,486` · 输出：`3,996,557`
- **可灵 4.5 视频生成与升格台账**：详见 [`videos_1080p/upscale_log.md`](videos_1080p/upscale_log.md) 与 [`videos/jobs_*.md`](videos/)（最终实测结余 **`262.0`** 灵感值）。

---

## 目录结构

```text
Happy2027/
├── README.md                                  # 项目说明
├── LICENSE                                    # MITNC-1.0 (MIT + No Claude) 许可证
├── OUTLINE_V3.1.md / V3.3.md / V3.4.md        # 分镜大纲与美学规范
├── build_intro_cards_and_master.py            # 片头动效音效与终极 3,396 帧母带合成脚本
├── build_easter_egg_final.py                  # 片尾 7s 彩蛋 Funk 精混与挂接脚本
├── patch_v18_finale_kling1080.py              # 大结局可灵原生 1080p 补升合入脚本
├── fix_v18_video_clean*.py                    # V18 画面精修脚本
├── Suno/build_final_v18_exact2_v4.py          # EXACT2 十轨纯原速配乐与深渊低通母带脚本
├── style_d/v18/
│   ├── post/timeline.py                       # VFX01 朝阳丁达尔光束调色管线
│   ├── intro_cards/mcp_card*_16x9.png         # 三张终版开场卡
│   └── easter_egg/egg_essay_first_v2_16x9.png # 片尾彩蛋首帧
├── prompts/                                   # 全套可灵 4.5 中文提示词（至 V18 + 彩蛋）
├── references/                                # AI 娘官方人设参考图
├── videos/                                    # V3–V6 里程碑存档成片与各批次执行日志
└── videos_1080p/
    ├── COVER_2026_AI_BATTLE_16x9.{png,jpg}    # 16:9 全满横版封面
    ├── COVER_2026_AI_BATTLE_3x4.{png,jpg}     # 3:4 全满竖版封面
    └── upscale_log.md                         # 1080p 正片升级与灵感值完整对账台账
```

---

## 致谢与参考

- **协议来源**：[`the-shop/mitnc`](https://github.com/the-shop/mitnc) (`MITNC-1.0`)
- **动作片提示词规范**：[`liangdabiao/anime-action-sakuga`](https://github.com/liangdabiao/anime-action-sakuga)
- **视频生成模型**：可灵 AI（`kling-video-v4_5_preview`）
- **配乐来源**：Suno 10 分轨原速母带精混
- **联合导演**：Antigravity × Codex Astra 6.3
