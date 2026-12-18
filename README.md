# bioelectric-video-stock

生物电 / 神经电生理 / 表面肌电（sEMG）视频素材库（共 **81 支高清视频素材** + 1 套离线膜电位交互仿真器 + 5 课 43 单元原版课程文本归档）。

> 本仓库定位为实验研究与视频剪辑工作台素材库：**7 条原创无字 H3 动态底片**、**6 条 1955 公共领域 16mm 1080p 空镜**、**交互仿真 HTML**、**静态首帧与全部联系表** 直接存放在 Git 仓库中（`git clone` 秒拉）；全部 **68 支完整课程/胶片原片（`1.43 GB`）** 存放在本仓库 Release [`v1.0.0-course-raw`](https://github.com/makoshan/bioelectric-video-stock/releases/tag/v1.0.0-course-raw)，每条均可点击下方表格直链下载。

## 一、视觉联检总览（直接看图选镜头）

### 1.1 原创无字 MiniMax H3 科教底片 — 7 镜全览（已过防恐怖谷血肉硬门禁）
![7 Original Clean H3 Bioelectric Clips](sheets/sheet_original_h3_stock_all7.jpg)

### 1.2 四大视觉风格代表 — 4 镜精选
![4 Style Representatives](sheets/sheet_original_h3_stock_2x2.jpg)

### 1.3 HarvardX MCB80.1x 全量 67 支课程与动画视频总览墙
**Part 1（V000100 – V003900，共 36 支：水彩剪纸、示波器实拍、Backyard Brains EMG 实验）**
![MCB80.1x Part 1 (36 videos)](sheets/sheet_mcb80x_all_part1_36.jpg)

**Part 2（V004000 – V007100，共 31 支：纯白底 Guided Interactivity 离子通道/RC 电路/髓鞘传导/公式动画）**
![MCB80.1x Part 2 (31 videos)](sheets/sheet_mcb80x_all_part2_31.jpg)

## 二、仓库直存素材（克隆即用，无需下大文件）

### 2.1 原创 MiniMax H3 无字动态底片（7 条 × 5.1s，`1024×576 @ 24fps`）
| 文件 | 风格与画面 | 对应主题 |
| :--- | :--- | :--- |
| [`original_stock/h3_clips/s01_papercut_ion_channels.mp4`](original_stock/h3_clips/s01_papercut_ion_channels.mp4) | 桌面水彩剪纸：磷脂双层膜 + 紫 `K+` / 蓝 `Na+` 通道开合 | 静息电位 / 离子过滤 |
| [`original_stock/h3_clips/s02_clean_emg_wristband.mp4`](original_stock/h3_clips/s02_clean_emg_wristband.mp4) | 极简钢笔墨线（防血肉硬门禁版）：暖纸网格 + 炭黑手环 + 浮空脉冲丝带 | 表面肌电 / OpenEMG / Meta 腕带 |
| [`original_stock/h3_clips/s03_ink_neuron_saltatory.mp4`](original_stock/h3_clips/s03_ink_neuron_saltatory.mp4) | 黑白高反差木刻钢笔：多极运动神经元髓鞘跳跃传导与突触释放 | 神经传导 / 动作电位 |
| [`original_stock/h3_clips/s04_gouache_ion_diffusion.mp4`](original_stock/h3_clips/s04_gouache_ion_diffusion.mp4) | 扁平手绘水粉动效：深藏青 vs 雾霾蓝分屏 + 珊瑚红门控扩散 | 浓度梯度 / 扩散平衡 |
| [`original_stock/h3_clips/s05_rc_membrane_circuit.mp4`](original_stock/h3_clips/s05_rc_membrane_circuit.mp4) | 桌面水彩剪纸：细胞膜双层串联陶土红锯齿电阻 + 灰蓝电容板与金色电荷流 | 被动膜特性 / RC 低通电路 |
| [`original_stock/h3_clips/s06_sodium_potassium_pump.mp4`](original_stock/h3_clips/s06_sodium_potassium_pump.mp4) | 桌面水彩剪纸：珊瑚琥珀 `Na+/K+` 旋转泵 + 3 蓝 `Na+` / 2 紫 `K+` + 金色 ATP 星 | 钠钾泵主动转运 |
| [`original_stock/h3_clips/s07_three_electrode_diff.mp4`](original_stock/h3_clips/s07_three_electrode_diff.mp4) | 极简钢笔墨线：三电极导联接入炭黑示波器 + 翠绿 EMG 波形扫描 | DIY 肌电 / 参考电极差分降噪 |

- 对应高清无字首帧位于 `original_stock/keyframes/`；批跑脚本 [`original_stock/batch_gen_original_h3.py`](original_stock/batch_gen_original_h3.py) 内置防恐怖谷血肉硬门禁 `assert_safe_bio_prompt()`。

### 2.2 1955 公共领域《The Human Brain》16mm 精选 1080p 空镜（6 条 × 5.0s）
- [`public_domain_16mm/clips/pd01_brain_rotating_black_5s.mp4`](public_domain_16mm/clips/pd01_brain_rotating_black_5s.mp4) — 纯黑背景旋转人脑模型
- [`public_domain_16mm/clips/pd02_cortex_motor_diagram_5s.mp4`](public_domain_16mm/clips/pd02_cortex_motor_diagram_5s.mp4) — 1950s 手绘大脑皮层解剖区动图
- [`public_domain_16mm/clips/pd03_speech_walking_cortex_5s.mp4`](public_domain_16mm/clips/pd03_speech_walking_cortex_5s.mp4) — 皮层语言区与行走运动区呼出动画
- [`public_domain_16mm/clips/pd04_brain_regions_highlight_5s.mp4`](public_domain_16mm/clips/pd04_brain_regions_highlight_5s.mp4) — 大脑多分区联动高亮动画
- [`public_domain_16mm/clips/pd05_piano_fine_motor_5s.mp4`](public_domain_16mm/clips/pd05_piano_fine_motor_5s.mp4) — 钢琴演奏精细手指运动控制
- [`public_domain_16mm/clips/pd06_visual_memory_flow_5s.mp4`](public_domain_16mm/clips/pd06_visual_memory_flow_5s.mp4) — 视觉输入到大脑信息检索复古流程图
- 完整 10 分钟 16mm 原片（61.6 MB）：[0433_Human_Brain_1955_16mm_PublicDomain.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/0433_Human_Brain_1955_16mm_PublicDomain.mp4)

### 2.3 交互动画模板与原版课程文本
- [`interactive_templates/guided-interactivity-template.html`](interactive_templates/guided-interactivity-template.html) — 离线可拖拽 `P_K` / `P_Na` 与胞外浓度滑块的膜电位/动作电位实时交互仿真器（支持直接录屏做视频素材）
- [`harvard_mcb80x_texts/`](harvard_mcb80x_texts/) — 第 1–5 课共 43 单元完整文本与思考题归档

## 三、HarvardX MCB80.1x 全量 67 支课程视频下载表（共 `1368.4 MB`，托管于 GitHub Release）

| 编号 | 分组 | 文件名（点击直链下载） | 时长 | 分辨率 | 体积 |
| :---: | :--- | :--- | :---: | :---: | :---: |
| `V000100` | L1_Resting | [05_history_of_bioelectricity_V000100.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/05_history_of_bioelectricity_V000100.mp4) | `120.6s` | `1280x720` | `10.9 MB` |
| `V000200` | MCB80x | [mcb80x_V000200_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V000200_mcb80x_unit.mp4) | `274.8s` | `1280x720` | `20.6 MB` |
| `V000300` | L1_Resting | [mcb80x_V000300_l1_resting_diffusion_and_electrostatics.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V000300_l1_resting_diffusion_and_electrostatics.mp4) | `113.2s` | `1280x720` | `8.1 MB` |
| `V000400` | L1_Resting | [06_resting_potential_V000400.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/06_resting_potential_V000400.mp4) | `248.6s` | `1280x720` | `16.2 MB` |
| `V000500` | MCB80x | [mcb80x_V000500_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V000500_mcb80x_unit.mp4) | `767.6s` | `1280x720` | `74.1 MB` |
| `V000600` | L1_Resting | [07_ion_filters_V000600.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/07_ion_filters_V000600.mp4) | `204.1s` | `1280x720` | `13.0 MB` |
| `V000700` | L1_Resting | [08_sodium_potassium_pump_V000700.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/08_sodium_potassium_pump_V000700.mp4) | `217.3s` | `1280x720` | `13.5 MB` |
| `V000800` | MCB80x | [mcb80x_V000800_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V000800_mcb80x_unit.mp4) | `105.2s` | `1280x720` | `7.6 MB` |
| `V000900` | MCB80x | [mcb80x_V000900_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V000900_mcb80x_unit.mp4) | `220.1s` | `1280x720` | `15.5 MB` |
| `V001100` | L3_ActionPot | [10_voltage_gated_channels_V001100.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/10_voltage_gated_channels_V001100.mp4) | `169.8s` | `1280x720` | `11.4 MB` |
| `V001200` | MCB80x | [mcb80x_V001200_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V001200_mcb80x_unit.mp4) | `205.7s` | `1280x720` | `10.8 MB` |
| `V001300` | MCB80x | [mcb80x_V001300_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V001300_mcb80x_unit.mp4) | `178.7s` | `1280x720` | `10.4 MB` |
| `V001400` | L3_ActionPot | [09_fundamentals_action_potential_V001400.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/09_fundamentals_action_potential_V001400.mp4) | `281.6s` | `1280x720` | `20.5 MB` |
| `V001500` | MCB80x | [mcb80x_V001500_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V001500_mcb80x_unit.mp4) | `584.1s` | `1280x720` | `44.5 MB` |
| `V001600` | L4_Propagation | [11_signals_in_nervous_system_V001600.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/11_signals_in_nervous_system_V001600.mp4) | `115.4s` | `1280x720` | `12.4 MB` |
| `V001700` | MCB80x | [mcb80x_V001700_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V001700_mcb80x_unit.mp4) | `135.8s` | `1280x720` | `6.5 MB` |
| `V001800` | MCB80x | [mcb80x_V001800_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V001800_mcb80x_unit.mp4) | `185.6s` | `1280x720` | `8.8 MB` |
| `V001900` | MCB80x | [mcb80x_V001900_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V001900_mcb80x_unit.mp4) | `410.0s` | `1280x720` | `63.6 MB` |
| `V002000` | MCB80x | [mcb80x_V002000_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V002000_mcb80x_unit.mp4) | `505.6s` | `1280x720` | `69.4 MB` |
| `V002100` | MCB80x | [mcb80x_V002100_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V002100_mcb80x_unit.mp4) | `160.2s` | `1280x720` | `12.5 MB` |
| `V002200` | L4_Propagation | [mcb80x_V002200_l4_propagation_signals_as_state.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V002200_l4_propagation_signals_as_state.mp4) | `115.2s` | `1280x720` | `12.8 MB` |
| `V002300` | MCB80x | [mcb80x_V002300_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V002300_mcb80x_unit.mp4) | `303.4s` | `1280x720` | `24.6 MB` |
| `V002400` | L4_Propagation | [12_myelinated_axons_V002400.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/12_myelinated_axons_V002400.mp4) | `176.5s` | `1280x720` | `15.3 MB` |
| `V002500` | MCB80x | [mcb80x_V002500_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V002500_mcb80x_unit.mp4) | `784.9s` | `1280x720` | `90.1 MB` |
| `V002600` | DIY_BackyardBrains | [02_electrode_referencing_V002600.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/02_electrode_referencing_V002600.mp4) | `359.5s` | `1280x720` | `32.4 MB` |
| `V002700` | DIY_BackyardBrains | [01_emg_the_electromyograph_V002700.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/01_emg_the_electromyograph_V002700.mp4) | `407.4s` | `1280x720` | `54.2 MB` |
| `V002800` | DIY_BackyardBrains | [04_rate_coding_V002800.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/04_rate_coding_V002800.mp4) | `516.1s` | `1280x720` | `38.8 MB` |
| `V002900` | DIY_BackyardBrains | [mcb80x_V002900_diy_backyardbrains_neuropharmacology.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V002900_diy_backyardbrains_neuropharmacology.mp4) | `449.0s` | `1280x720` | `46.5 MB` |
| `V003100` | DIY_BackyardBrains | [03_recording_stimulating_nerve_V003100.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/03_recording_stimulating_nerve_V003100.mp4) | `1629.4s` | `1280x720` | `243.1 MB` |
| `V003200` | MCB80x | [00_intro_mcb80x_V003200.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/00_intro_mcb80x_V003200.mp4) | `91.6s` | `1280x720` | `7.5 MB` |
| `V003300` | MCB80x | [mcb80x_V003300_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V003300_mcb80x_unit.mp4) | `205.7s` | `1280x720` | `10.8 MB` |
| `V003500` | MCB80x | [mcb80x_V003500_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V003500_mcb80x_unit.mp4) | `999.9s` | `1280x720` | `118.5 MB` |
| `V003600` | DIY_BackyardBrains | [mcb80x_V003600_diy_backyardbrains_grasshopper_vision.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V003600_diy_backyardbrains_grasshopper_vision.mp4) | `1001.8s` | `1280x720` | `100.4 MB` |
| `V003700` | L3_ActionPot | [mcb80x_V003700_l3_actionpot_the_currents_behind_the_action_potential.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V003700_l3_actionpot_the_currents_behind_the_action_potential.mp4) | `46.7s` | `1280x720` | `1.0 MB` |
| `V003800` | MCB80x | [mcb80x_V003800_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V003800_mcb80x_unit.mp4) | `85.1s` | `1280x720` | `1.6 MB` |
| `V003900` | MCB80x | [mcb80x_V003900_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V003900_mcb80x_unit.mp4) | `189.4s` | `1280x720` | `3.4 MB` |
| `V004000` | L3_ActionPot | [mcb80x_V004000_l3_actionpot_the_currents_behind_the_action_potential.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V004000_l3_actionpot_the_currents_behind_the_action_potential.mp4) | `185.2s` | `1280x720` | `3.8 MB` |
| `V004100` | L1_Resting | [mcb80x_V004100_l1_resting_the_ghk_equation.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V004100_l1_resting_the_ghk_equation.mp4) | `293.4s` | `1280x720` | `15.7 MB` |
| `V004200` | MCB80x | [mcb80x_V004200_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V004200_mcb80x_unit.mp4) | `48.8s` | `1280x720` | `0.8 MB` |
| `V004400` | MCB80x | [mcb80x_V004400_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V004400_mcb80x_unit.mp4) | `159.3s` | `1280x720` | `3.1 MB` |
| `V004500` | MCB80x | [mcb80x_V004500_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V004500_mcb80x_unit.mp4) | `246.3s` | `1280x720` | `5.1 MB` |
| `V004600` | MCB80x | [mcb80x_V004600_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V004600_mcb80x_unit.mp4) | `77.8s` | `1280x720` | `1.3 MB` |
| `V004700` | L4_Propagation | [mcb80x_V004700_l4_propagation_myelination_i.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V004700_l4_propagation_myelination_i.mp4) | `60.7s` | `1280x720` | `1.2 MB` |
| `V004800` | MCB80x | [mcb80x_V004800_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V004800_mcb80x_unit.mp4) | `100.9s` | `1280x720` | `1.7 MB` |
| `V004900` | L4_Propagation | [mcb80x_V004900_l4_propagation_myelination_i.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V004900_l4_propagation_myelination_i.mp4) | `174.7s` | `1280x720` | `3.4 MB` |
| `V005000` | L3_ActionPot | [mcb80x_V005000_l3_actionpot_the_phases_of_the_action_potential.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V005000_l3_actionpot_the_phases_of_the_action_potential.mp4) | `146.1s` | `1280x720` | `3.0 MB` |
| `V005100` | L3_ActionPot | [mcb80x_V005100_l3_actionpot_the_phases_of_the_action_potential.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V005100_l3_actionpot_the_phases_of_the_action_potential.mp4) | `91.3s` | `1280x720` | `1.9 MB` |
| `V005200` | L4_Propagation | [mcb80x_V005200_l4_propagation_myelination_ii.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V005200_l4_propagation_myelination_ii.mp4) | `96.4s` | `1280x720` | `1.7 MB` |
| `V005300` | MCB80x | [mcb80x_V005300_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V005300_mcb80x_unit.mp4) | `58.3s` | `1280x720` | `1.1 MB` |
| `V005400` | L4_Propagation | [mcb80x_V005400_l4_propagation_myelination_i.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V005400_l4_propagation_myelination_i.mp4) | `102.9s` | `1280x720` | `1.9 MB` |
| `V005500` | MCB80x | [mcb80x_V005500_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V005500_mcb80x_unit.mp4) | `63.2s` | `1280x720` | `1.1 MB` |
| `V005600` | L3_ActionPot | [mcb80x_V005600_l3_actionpot_the_phases_of_the_action_potential.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V005600_l3_actionpot_the_phases_of_the_action_potential.mp4) | `135.6s` | `1280x720` | `2.4 MB` |
| `V005700` | MCB80x | [mcb80x_V005700_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V005700_mcb80x_unit.mp4) | `148.9s` | `1280x720` | `2.5 MB` |
| `V005800` | L4_Propagation | [mcb80x_V005800_l4_propagation_speeding_up_the_action_potential.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V005800_l4_propagation_speeding_up_the_action_potential.mp4) | `68.5s` | `1280x720` | `1.2 MB` |
| `V005900` | L4_Propagation | [mcb80x_V005900_l4_propagation_speeding_up_the_action_potential.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V005900_l4_propagation_speeding_up_the_action_potential.mp4) | `104.4s` | `1280x720` | `1.9 MB` |
| `V006000` | L1_Resting | [mcb80x_V006000_l1_resting_the_nernst_potential.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V006000_l1_resting_the_nernst_potential.mp4) | `53.5s` | `1280x720` | `1.8 MB` |
| `V006100` | MCB80x | [mcb80x_V006100_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V006100_mcb80x_unit.mp4) | `167.6s` | `1280x720` | `4.1 MB` |
| `V006200` | L1_Resting | [mcb80x_V006200_l1_resting_the_nernst_potential.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V006200_l1_resting_the_nernst_potential.mp4) | `304.6s` | `1280x720` | `14.0 MB` |
| `V006300` | MCB80x | [mcb80x_V006300_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V006300_mcb80x_unit.mp4) | `68.3s` | `1280x720` | `1.4 MB` |
| `V006400` | MCB80x | [mcb80x_V006400_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V006400_mcb80x_unit.mp4) | `87.9s` | `1280x720` | `1.8 MB` |
| `V006500` | MCB80x | [mcb80x_V006500_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V006500_mcb80x_unit.mp4) | `142.5s` | `1280x720` | `4.3 MB` |
| `V006600` | MCB80x | [mcb80x_V006600_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V006600_mcb80x_unit.mp4) | `309.4s` | `1280x720` | `9.2 MB` |
| `V006700` | MCB80x | [mcb80x_V006700_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V006700_mcb80x_unit.mp4) | `83.8s` | `1280x720` | `1.6 MB` |
| `V006800` | MCB80x | [mcb80x_V006800_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V006800_mcb80x_unit.mp4) | `45.0s` | `1280x720` | `0.8 MB` |
| `V006900` | L3_ActionPot | [mcb80x_V006900_l3_actionpot_the_currents_behind_the_action_potential.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V006900_l3_actionpot_the_currents_behind_the_action_potential.mp4) | `246.3s` | `1280x720` | `5.1 MB` |
| `V007000` | MCB80x | [mcb80x_V007000_mcb80x_unit.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V007000_mcb80x_unit.mp4) | `300.6s` | `1280x720` | `9.1 MB` |
| `V007100` | L1_Resting | [mcb80x_V007100_l1_resting_the_nernst_potential.mp4](https://github.com/makoshan/bioelectric-video-stock/releases/download/v1.0.0-course-raw/mcb80x_V007100_l1_resting_the_nernst_potential.mp4) | `300.6s` | `1280x720` | `9.1 MB` |
