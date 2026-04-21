# Clinical Design Core

## Purpose

Use this card for cross-indication clinical-design logic before writing a detailed strategy or synopsis.

This file does not replace indication-specific modules. It provides the common design spine that should be reused across acne, rosacea, fungal infection, AGA, warts, and other topical indications.

## When to Use

Read this file when the answer needs to define or justify:

- primary and secondary endpoint hierarchy
- control group choice
- treatment duration and assessment timing
- estimand-like clinical question
- multiplicity and endpoint family control
- missing-data and intercurrent-event handling
- adaptive, enrichment, or dose-ranging logic
- confirmatory strength when only limited precedent exists

## Official Source Types

### ICH/FDA Clinical Design Guidance

Use these as the highest-level design principles for FDA-facing or dual-region work:

- ICH E8(R1), General Considerations for Clinical Studies: `https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e8r1-general-considerations-clinical-studies`
- ICH E9, Statistical Principles for Clinical Trials: `https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e9-statistical-principles-clinical-trials`
- ICH E9(R1), Estimands and Sensitivity Analysis: `https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e9r1-statistical-principles-clinical-trials-addendum-estimands-and-sensitivity-analysis-clinical`
- ICH E10, Choice of Control Group and Related Issues in Clinical Trials: `https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e10-choice-control-group-and-related-issues-clinical-trials`
- FDA Multiple Endpoints in Clinical Trials: `https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials-guidance-industry`
- FDA Adaptive Design Clinical Trials for Drugs and Biologics: `https://www.fda.gov/regulatory-information/search-fda-guidance-documents/adaptive-design-clinical-trials-drugs-and-biologics-guidance-industry`

### China Clinical Design and Clinical Pharmacology Sources

Use these through `references/regulatory/china-official-source-index.md` and the repo-bundled China cards:

- 局部给药局部起效的药物临床试验技术指导原则
- 化学药品改良型新药临床试验指导原则
- 药物暴露-效应关系研究技术指导原则
- 药物临床试验申请临床评价技术指导原则
- 创新药临床药理学研究技术指导原则
- 化学药创新药临床单次和多次给药剂量递增药代动力学研究技术指导原则

For China-only work, these China sources are the controlling regulatory layer. ICH/FDA design guidance may still be useful as scientific design logic, but should be labeled as supportive rather than China-specific regulatory requirement.

## Design Spine for Topical Clinical Strategy

### 1. Define the clinical question first

Before recommending Phase 1 to Phase 3, state the decision question in plain language:

- Is the product mainly trying to prove local efficacy?
- Is the key uncertainty systemic exposure under maximal or repeated use?
- Is the key uncertainty local tolerability on diseased skin?
- Is the program trying to bridge a known active, or establish a new mechanism?
- Is the claim acute treatment, recurrence prevention, maintenance, or symptom control?

### 2. Pick the control by claim and ethics

Common choices:

- vehicle control when the drug effect needs to be isolated
- active control when standard therapy is clinically or ethically important
- add-on or background-care design when withholding care is not appropriate
- dose or concentration arms when dose-response is a key unresolved question

For topical products, vehicle control is often scientifically useful but can be difficult when the vehicle has meaningful barrier, emollient, keratolytic, or film-forming effects. State this explicitly.

### 3. Define the endpoint hierarchy

Each strategy answer should identify:

- one primary efficacy endpoint or a clearly justified co-primary structure
- key secondary endpoints that support the intended claim
- safety endpoints that are specific to local application
- timing of the primary assessment
- whether recurrence or durability is part of the claim

Avoid listing many endpoints without hierarchy. If multiple domains are clinically important, explain whether they are confirmatory, supportive, or exploratory.

### 4. Use estimand-like thinking

For synopsis-depth output, describe the treatment effect question using practical components:

- population: who is being evaluated
- treatment condition: product, strength, regimen, treated area
- comparator: vehicle, active control, standard care, or dose arm
- endpoint: what is measured
- time point: when it is measured
- intercurrent events: rescue therapy, discontinuation, recurrence, poor adherence, or site infection

The answer does not need formal statistical prose, but it should avoid ambiguous claims such as "improves disease" without defining what improvement means.

### 5. Handle multiplicity early

When there are multiple primary endpoints, multiple doses, multiple body sites, or both investigator and patient-reported endpoints, flag the need for a multiplicity strategy.

Do not promise that all endpoints can be tested confirmatorily unless the strategy includes a clear hierarchy or adjustment concept.

### 6. Plan missing-data and rescue logic

Topical dermatology trials often face:

- early discontinuation due to irritation
- use of rescue medication
- missed visits or imaging variability
- lesion recurrence after clearance
- treatment of new lesions

At strategy level, state whether these events threaten the primary endpoint and whether the design should define them prospectively.

## Topical-Specific Application

### Local efficacy endpoints

Use disease-specific modules first, then apply this rule:

- lesion-count endpoints work best when lesions are countable and clinically meaningful
- global-assessment endpoints need standardized assessor training and clear success thresholds
- mycological endpoints are essential when eradication matters, as in superficial fungal infection
- hair-growth endpoints often need photographic control, standardized target areas, and longer follow-up
- recurrence endpoints matter when the intended value is durable clearance

### Local safety endpoints

Topical programs should usually include:

- application-site reactions
- irritation, burning, pain, pruritus, dryness, erosion, or dermatitis as relevant
- treatment interruption and discontinuation due to local events
- special-site safety when used on face, scalp, intertriginous skin, genital/perianal area, or damaged skin

### Early clinical design

Use `references/early-phase-design-rules.md` for detailed SAD/MAD and healthy-volunteer versus patient logic.

This file adds the cross-cutting rule: the early study should answer the uncertainty that matters most for progression, not merely copy a generic Phase 1 sequence.

## Conservative vs Aggressive Use

### Conservative

Use when:

- the endpoint has limited precedent
- the vehicle may have its own activity
- the anatomical site changes local tolerability or exposure
- the product is innovative or has limited human topical experience
- dose-response or duration is weakly supported

Typical design behavior:

- more dose or regimen exploration
- clearer vehicle or active-control justification
- earlier patient proof-of-concept
- stronger recurrence or durability follow-up when relevant

### Aggressive

Use only when:

- disease endpoint precedent is strong
- the active ingredient or class has supportive topical experience
- safety and systemic exposure uncertainty are low
- the claim is narrow and operationally measurable

Typical design behavior:

- smaller early package
- fewer dose levels
- faster transition to pivotal-enabling study
- reliance on public review, PSG, or registry precedent as supportive rather than controlling evidence

## Output Requirement

For each major design recommendation, include:

- evidence type
- evidence point
- applicability condition

Example:

```text
建议以 vehicle-controlled 患者研究作为早期 PoC 主体。
依据类型：临床设计原则 + 外用制剂疾病场景。
依据要点：当前核心问题是病损皮肤上的局部疗效和局部耐受，而非单纯健康皮肤安全性。
适用前提：非临床安全性足以支持患者局部给药，且系统暴露风险可通过早期 PK 或安全监测控制。
```
