#!/usr/bin/env python3
"""更新 improvement_dossier：状态段 + 对账表并入状态 + 统稿落地说明。"""
from pathlib import Path
import re
paths=[Path('/workspace/claude_review/improvement_dossier.md'),
       Path('/workspace/artifacts_repo/mandelbrot/phase1_revision/claude_review/improvement_dossier.md')]

NEW_STATE="""## 并入状态

- **阶段 A（已并入）**：ft_g0、ft_i2、imp_6_e3、imp_6_e4、imp_6_f5，纯文本无争议修正。
- **统稿落地（已并入，2026-12-05）**：其余 39 条补丁已由 GPT 作者以「逐字段统稿整合」方式真正并入定稿（新通道 `gpt-6.2-astra`，`xhigh` 思考档，单字段单请求 + `max_tokens=None` + 流式抗截断）。runner 只做拆分、写回与校验，不裁决数学。落地产物：
  - 统一符号表：`landing/notation.md`（由 imp_6_f1 / imp_7_f0 / ft_g2 / ft_m5 四套冲突方案裁决出唯一约定，按定义替换）。
  - §4–§7 定稿：`phase1_revision/residue_distance_improvement.md`、`unified_certificate.md`、`experiment_report.md`、`formalization_matrix.md` 的 38 个 JSON 字段已整合对应补丁；统一记号 `F_n/Q_q/Q_3`、输入误差 `e`、目标精度 `ρ`、隔离盘 `D̄(z_I,r_I)` 等。
  - README：新增「主要结果一览 + 参考文献」（ft_s0）、「随文文件索引」（ft_s1），并修正 §7 状态一致性（ft_i1）、§5 逻辑地位（ft_m4）、§6 记录表指向原表（ft_s2）。
  - 中英 PDF 已据落地后的 README 重新渲染：`README.zh.pdf`、`README.en.pdf`。
  - 校验：4 份定稿 JSON 合法、字段齐全；交付文件无「本轮/题面/未落盘」等过程措辞残留；关键数学常量（`4^{q+1}`、`2^{(5q-1)/2}`、`Q_3=c³+2c²+c+1`、`27/23` 等）保留。
- **说明**：本轮为体例/记号/状态/出处的统稿落地，不改变任何数学结论。GPT 对 44 条意见全程 IMPROVE、0 抗辩。统稿逐字段原文与原始定稿备份见 `landing/out/` 与各 `.pre_landing.bak`。
"""

NOTE="""## 统稿落地补丁→定稿位置对账（2026-12-05）

| 补丁组 | 落点 | 说明 |
|---|---|---|
| imp_5_e0/f3、ft_m1（§4 加权） | `residue_distance_improvement.md`: weighted_estimate / relaxation_sources | 加权严格性、$C_q^*$ 与 $C_q$ 区分 |
| imp_5_f0/f1、ft_g1/g2/g3/m5/m6/s1 | §4 relaxation_sources / local_bounds / exact_period_split | Gleason 引理前置、统一符号表、一元特化指数 |
| imp_5_f2、ft_i2/s1 | §4 low_period_check / boundary | mpmath 复核状态、过程措辞清理 |
| imp_6_e0/e1/f2、ft_g1 | `unified_certificate.md`: identity | 三周期端点匹配、双曲分量归属 |
| imp_6_e2/e4 | §5 error_bound / existence | 半径选取、闭盘见证 |
| imp_6_f0/f1/f3/f4/f5、ft_m1/s1 | §5 各字段 | 前置约定、全章符号表、三值认证器、算例规范化 |
| imp_7_f0/f1、ft_s2 | `experiment_report.md`: q3_design 等 8 字段 | §6 统一记号、命题 6.Q3、20 字段指向原表 |
| imp_8_e0/e1/f0/f1/f2/f3/f4、ft_g1/i1 | `formalization_matrix.md`: original_first / axiom_policy / coverage_audit / formalization_matrix | 公理审计记号、泰勒余项实值性、Lean 草案移附录 |
| ft_i0/i3/m0/m2/m3/m4/m7/s0/s1/s2、ft_g2/m5 | README.md / README.en.md | 验证状态、Claude 轮记录、主要结果一览、参考文献、文件索引 |

"""

for p in paths:
    s=p.read_text(encoding='utf-8')
    # 替换状态段
    s=re.sub(r'## 并入状态\n.*?(?=## 补丁→定稿位置对账)',NEW_STATE+'\n',s,flags=re.S)
    # 对账表：把"增强稿待并入"->"已并入(统稿落地)"
    s=s.replace('| 增强稿待并入 |','| 已并入(统稿落地) |')
    # 在"## 补丁全文"前插入统稿对账
    s=s.replace('## 补丁全文（按来源分组）',NOTE+'## 补丁全文（按来源分组）',1)
    p.write_text(s,encoding='utf-8')
    print('updated',p)
