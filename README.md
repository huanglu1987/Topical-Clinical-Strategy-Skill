# Topical Clinical Strategy Skill

用于 `中国 / FDA` 皮肤外用、局部起效小分子制剂临床开发策略设计的 Codex SKILL。

当前版本支持：

- `策略版`
- `方案纲要版（synopsis）`
- `创新药 + 改良型新药`
- 常见剂型：
  - 乳膏
  - 凝胶
  - 软膏
  - 乳液
  - 搽剂
  - 喷雾
  - 泡沫
  - `涂膜剂 / 成膜溶液`
- 当前重点适应症：
  - 痤疮
  - 玫瑰痤疮
  - 浅表真菌感染
  - AGA
  - AD
  - 银屑病
  - 脂溢性皮炎
  - 白癜风
  - 斑秃
  - 放射性皮炎
  - 皮肤疣 / 生殖器疣

## 仓库结构

```text
.
├── topical-clinical-strategy/          # 技能主体
├── scripts/install_topical_clinical_strategy_skill.sh
└── TEAM_STANDARD_RUN_TEMPLATE.md       # 团队统一提问模板
```

## 1. 安装到本机 Codex

```bash
git clone https://github.com/huanglu1987/Topical-Clinical-Strategy-Skill.git
cd Topical-Clinical-Strategy-Skill
bash scripts/install_topical_clinical_strategy_skill.sh
```

默认会安装到：

```bash
${CODEX_HOME:-$HOME/.codex}/skills/topical-clinical-strategy
```

如果需要自定义 `CODEX_HOME`：

```bash
export CODEX_HOME=/your/custom/codex/home
bash scripts/install_topical_clinical_strategy_skill.sh
```

## 2. 如何使用

建议所有同事优先使用固定模板：

- [TEAM_STANDARD_RUN_TEMPLATE.md](./TEAM_STANDARD_RUN_TEMPLATE.md)

如果需要先看技能结构和规则层入口：

- [SKILL.md](./topical-clinical-strategy/SKILL.md)
- [workflow.md](./topical-clinical-strategy/references/workflow.md)
- [worked-examples/index.md](./topical-clinical-strategy/references/worked-examples/index.md)
- [case-library/index.md](./topical-clinical-strategy/references/case-library/index.md)

## 3. 推荐提问方式

### 策略版

适合：

- 判断注册路径
- 比较保守 / 激进路线
- 看关键证据缺口
- 做项目早期可行性判断

示例：

```text
请用策略版输出该项目的中国临床开发路径，并同时给出保守路径和激进路径。若需引用最新监管资料，请联网并仅使用官方来源。
```

### 方案纲要版（synopsis）

适合：

- 研究顺序已经要落到项目层面
- 需要细化健康人 / 患者
- 需要写清楚 SAD / MAD / 患者 PK / 转段门槛

示例：

```text
请用方案纲要版（synopsis）输出该项目的临床开发路径，重点写清楚早期研究顺序、健康人还是患者先入、SAD/MAD、患者PK和Go/No-Go门槛。若需引用最新监管资料，请联网并仅使用官方来源。
```

## 4. 团队统一使用建议

为了让同一个品种在不同同事电脑上跑出来的结果尽量一致，建议统一：

- 使用同一个仓库版本
- 使用同一份输入字段模板
- 明确要求输出 `策略版` 或 `方案纲要版（synopsis）`
- 默认要求：
  - 同时给出 `保守路径` 和 `激进路径`
  - 若需最新资料，`仅联网检索官方来源`

尤其要注意：

- `成膜溶液 / 涂膜剂` 是独立剂型，不要简写成普通 `溶液`
- 中国项目若要更稳，输入里尽量补：
  - 目标浓度/规格
  - 剂型关键点
  - 拟定临床优势
  - 是否已有非临床或早期人体数据

## 5. 资料层说明

这个仓库的目标是“公开可分发 + 正常可用”，因此资料层采用：

- 仓库内规则卡 / 摘要卡 / worked examples
- 官方来源索引
- 需要时再联网获取 FDA / CDE / NMPA / ClinicalTrials.gov 最新资料

默认不镜像中国官方原始 PDF。

当前覆盖或会调用的官方来源类型包括：

- CDE / NMPA 指导原则与官方发布页面
- FDA guidance，包括 505(b)(2)、MUsT、适应症指导原则和 ICH 临床设计指导原则
- FDA PSG，用作外用制剂技术和等效性设计支持层
- Drugs@FDA、FDA label、review package，用作 FDA 已公开审评实践层
- ClinicalTrials.gov，用作同靶点、同适应症、同剂型临床设计先例层
- CDC 等官方公共卫生指南，仅在生殖器/肛周疣等特殊适应症需要疾病管理背景时作为支持层

## 6. 高价值入口

- [固定提问模板](./TEAM_STANDARD_RUN_TEMPLATE.md)
- [成膜溶液剂型卡](./topical-clinical-strategy/references/formulations/film-forming-solution.md)
- [临床设计通用骨架](./topical-clinical-strategy/references/regulatory/clinical-design-core.md)
- [synopsis 示例：度他雄胺成膜溶液 AGA 中国路径](./topical-clinical-strategy/references/worked-examples/dutasteride-film-forming-aga-cn-synopsis.md)
- [疣类示例：皮肤疣与生殖器疣分流路径](./topical-clinical-strategy/references/worked-examples/warts-cutaneous-genital-branching-cn.md)
- [适应症模块目录](./topical-clinical-strategy/references/indications/)

## 7. 本地校验

```bash
python3 scripts/validate_skill_structure.py
```

安装脚本语法检查：

```bash
bash -n scripts/install_topical_clinical_strategy_skill.sh
```
