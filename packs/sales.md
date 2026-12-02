# Sales and customers

Selling, customer success and buying: 18 skills in 3 packs. `./setup.sh --pack=sales` adds them all to the essentials, and each pack below can go on its own. [All packs](README.md)

## Prospecting, deals and proposals

`./setup.sh --pack=sales/selling` adds 13 skills: outreach, deal desks, RFPs, proposals and RevOps. It also puts `cold-email` in Claude's skill list, so Claude can use it mid-task without a search.

| Skill | What it does |
|---|---|
| [`channel-economics`](../skills/channel-economics/SKILL.md) | Use when reviewing or rebalancing direct vs. |
| [`cold-email`](../skills/cold-email/SKILL.md) | Write B2B cold emails and follow-up sequences that get replies. |
| [`commercial-forecaster`](../skills/commercial-forecaster/SKILL.md) | Use when building a quarterly bookings forecast, ARR projection, pipeline forecast, NRR projection, or commit/best-case/pipe-only board number — especially... |
| [`commercial-policy`](../skills/commercial-policy/SKILL.md) | Use when designing or revising a company's commercial policy — the rules of engagement governing discounts off list price, approver thresholds, exception... |
| [`commercial-skills`](../skills/commercial-skills/SKILL.md) | Use when reviewing, approving, or designing commercial motion — pricing models, deal review, discount approval, partnership economics, channel mix, commercial... |
| [`contract-and-proposal-writer`](../skills/contract-and-proposal-writer/SKILL.md) | Generate professional, jurisdiction-aware business documents: freelance contracts, project proposals, SOWs, NDAs, and MSAs. |
| [`deal-desk`](../skills/deal-desk/SKILL.md) | Use when reviewing a specific inbound deal before close — when sales has asked for a discount that exceeds AE authority, when the customer has redlined the... |
| [`partnerships-architect`](../skills/partnerships-architect/SKILL.md) | Use when a startup is approached by a prospective partner and someone has to decide should we sign this partner, at what partner tier (referral / reseller /... |
| [`prospecting`](../skills/prospecting/SKILL.md) | When the user wants to find, qualify, and build a list of prospects to reach out to — across B2B SaaS, general B2B, or local small businesses. |
| [`revops`](../skills/revops/SKILL.md) | When the user wants help with revenue operations, lead lifecycle management, or marketing-to-sales handoff processes. |
| [`rfp-responder`](../skills/rfp-responder/SKILL.md) | Use when an RFP, RFI, RFQ, security questionnaire, vendor questionnaire, or proposal request arrives and the team needs a structured response — parsing... |
| [`sales-enablement`](../skills/sales-enablement/SKILL.md) | When the user wants to create sales collateral, pitch decks, one-pagers, objection handling docs, or demo scripts. |
| [`sales-engineer`](../skills/sales-engineer/SKILL.md) | Analyzes RFP/RFI responses for coverage gaps, builds competitive feature comparison matrices, and plans proof-of-concept (POC) engagements for pre-sales... |

## Customer success and retention

`./setup.sh --pack=sales/customers` adds 3 skills: onboarding customers, churn and customer research.

| Skill | What it does |
|---|---|
| [`churn-prevention`](../skills/churn-prevention/SKILL.md) | When the user wants to reduce churn, build cancellation flows, set up save offers, recover failed payments, or implement retention strategies. |
| [`customer-research`](../skills/customer-research/SKILL.md) | When the user wants to conduct, analyze, or synthesize customer research. |
| [`customer-success-manager`](../skills/customer-success-manager/SKILL.md) | Monitors customer health, predicts churn risk, and identifies expansion opportunities using weighted scoring models for SaaS customer success. |

## Procurement and vendors

`./setup.sh --pack=sales/buying` adds 2 skills: buying, vendor scorecards and contracts with suppliers.

| Skill | What it does |
|---|---|
| [`procurement-optimizer`](../skills/procurement-optimizer/SKILL.md) | Use when running an annual SaaS audit, doing category-level spend review, or rationalizing the supplier base — when the user needs a spend audit, spend... |
| [`vendor-management`](../skills/vendor-management/SKILL.md) | Use when reviewing, scoring, or auditing third-party SaaS / vendor relationships — running a vendor scorecard with industry tuning, tracking SLA compliance... |
