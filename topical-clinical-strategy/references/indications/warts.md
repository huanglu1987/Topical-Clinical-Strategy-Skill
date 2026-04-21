# Warts Module

## Scope

Use this module for topical products intended to treat:

- cutaneous warts, including common warts and plantar warts
- external genital and perianal warts

Do not treat these as one undifferentiated indication. They share HPV-related biology, but the clinical setting, anatomical site, endpoint details, safety concerns, comparator logic, and public-health context differ materially.

## Required First Split

Before designing the path, classify the target indication as one of:

1. cutaneous common wart
2. plantar wart
3. external genital or perianal wart
4. broad wart program spanning more than one of the above

If the user says only "warts" or "疣", ask or infer the intended site. If the user explicitly lists both skin warts and genital warts, recommend separate development sub-programs unless there is a strong reason to share only early safety or formulation work.

## Priority Source Types

### Cutaneous warts

Use:

- FDA OTC monograph or official nonprescription wart-remover sources when salicylic-acid-like wart-remover precedent matters
- FDA labels or review material for any relevant approved topical product if a specific active is cited
- ClinicalTrials.gov for same-active, keratolytic, immunomodulatory, or destructive-therapy comparator precedent
- local dermatology standard-of-care context when China-only development is planned

### External genital and perianal warts

Use:

- CDC STI Treatment Guidelines for anogenital wart clinical-management context: `https://www.cdc.gov/std/treatment-guidelines/anogenital-warts.htm`
- FDA labels and Drugs@FDA pages for approved external genital/perianal wart products such as imiquimod, podofilox, and sinecatechins when FDA precedent matters
- ClinicalTrials.gov for endpoint timing, recurrence follow-up, and comparator patterns
- China CDE/NMPA topical local-effect guidance for China development strategy

For China-only projects, CDC and FDA labels are supportive clinical-design precedent, not controlling China regulatory requirements.

## Endpoint Logic

### Cutaneous common or plantar warts

Typical efficacy concepts:

- complete clearance of treated target wart or all treated warts
- reduction in wart count or lesion size
- time to clearance
- recurrence after clearance
- pain or function for plantar lesions, when relevant

Confirmatory endpoint choice should fit the claim. A product claiming faster clearance, higher complete clearance, better tolerability, or lower recurrence should not use the same endpoint package.

### External genital or perianal warts

Typical efficacy concepts:

- complete clearance of all baseline external genital or perianal warts
- partial clearance or wart-count reduction as supportive
- recurrence after complete clearance
- emergence of new lesions during follow-up
- local symptoms and treatment burden as supportive endpoints

Do not ignore recurrence. Genital wart programs often need a post-clearance follow-up period because durable clearance is clinically meaningful.

## Early Clinical Design Logic

### Healthy volunteers versus patients

Healthy-volunteer work may help with local tolerability on intact skin, but it often cannot answer the main clinical questions because wart tissue and special anatomical sites drive both delivery and tolerability.

For cutaneous warts:

- early patient PoC is usually more informative than a long healthy-volunteer package
- a short healthy-volunteer tolerability or irritation study can be reasonable if the formulation is irritating, keratolytic, film-forming, or contains a novel excipient

For external genital or perianal warts:

- patient-setting safety is especially important because the intended site may include sensitive, moist, or friction-prone skin
- healthy-volunteer data on arm or back skin should not be over-interpreted
- early design should consider privacy, sexual-health counseling, pregnancy precautions, partner exposure, and local reaction management

### SAD and MAD thinking

Classical systemic SAD/MAD is not automatically useful for locally acting wart products.

Use SAD-like escalation when:

- the active or excipient has meaningful irritation, caustic, immunostimulatory, or systemic concern
- concentration is novel
- treated area or occlusion-like exposure is uncertain
- genital/perianal use could magnify tolerability risk

Use MAD or repeat-dose patient work when:

- the intended regimen requires repeated application over weeks
- local reaction may accumulate
- film-forming or retention behavior may alter exposure
- systemic exposure could rise with repeated use or larger treated area

## Confirmatory Strategy

### Conservative path

Prefer when:

- the active is innovative or has little wart-specific topical history
- target site is genital/perianal
- the product is irritating, immunomodulatory, keratolytic, or film-forming
- recurrence or durability is part of the value proposition

Typical framework:

- early patient PoC with dose or regimen exploration
- explicit local tolerability monitoring
- controlled Phase 2 with vehicle and possibly active-control context
- pivotal study with complete-clearance endpoint and recurrence follow-up

### Aggressive path

Consider only when:

- the active ingredient, formulation class, and target site have strong precedent
- systemic exposure and local tolerability concerns are low
- the claim is narrow, such as treatment of limited cutaneous warts
- the user accepts higher regulatory uncertainty

Typical framework:

- focused tolerability and patient PoC
- compressed dose exploration if concentration rationale is strong
- direct transition into a controlled confirmatory-enabling study

## Special Safety and Operational Issues

For genital/perianal warts, always consider:

- pregnancy and contraception policy
- treatment-site privacy and standardized photography constraints
- partner exposure and sexual activity instructions during treatment
- STI counseling and co-infection context where clinically appropriate
- local ulceration, erosion, pain, burning, or severe inflammation

For plantar warts, consider:

- pain and walking function
- thicker stratum corneum and penetration limitations
- debridement or paring standardization if used
- longer time to clearance compared with small common warts

## Common Failure Patterns

Avoid:

- combining cutaneous and genital warts into one pivotal endpoint package
- assuming CDC treatment guidance is the same as drug-approval evidence
- treating salicylic-acid OTC precedent as enough for an innovative prescription product
- omitting recurrence follow-up when the claim implies durable clearance
- relying only on healthy-volunteer tolerability for genital/perianal use
- ignoring vehicle activity for keratolytic, occlusive, or film-forming products

## Output Rule

If both cutaneous and genital warts are in scope, the answer should include a short branching table:

- shared evidence that can support both programs
- cutaneous wart-specific evidence needs
- genital/perianal wart-specific evidence needs
- whether the recommended main path is one combined early package followed by separate Phase 2/3 programs, or fully separate development from the start
