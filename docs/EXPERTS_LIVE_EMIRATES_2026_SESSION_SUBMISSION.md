# Experts Live Emirates 2026 — Session Submission

> Draft proposal prepared for #ELUAE26. Primary track: **Data & Security**. Secondary: **AI & Copilot**.

---

## Session Title

**Fighting Financial Crime by Design: Building a Governed, Audit-Ready AML Response System with Power Automate and the Microsoft Cloud**

*Short title (for agenda):* **Governed AML Response with Power Automate & the Microsoft Cloud**

*Alternate titles if a different tone is preferred:*
- "AML Response, Automated and Governed: Power Automate + Fabric, Purview & Entra ID"
- "Secure by Design: A Banking AML Response Engine on the Power Platform"

---

## Session Format

**Breakout Session — 50 minutes (including live demo).**

> A Workshop (120-min lab) variant is available on request — see "Workshop Option" at the end.

---

## Area of Focus / Track

- **Primary:** Data & Security (Microsoft Fabric, Microsoft Purview, Entra ID, Data Compliance)
- **Secondary:** AI & Copilot (responsible, scoped AI Builder + Copilot usage)
- **Cross-cutting:** Business Talk (financial-services case study)

---

## Abstract (for the program / website)

Detecting suspicious activity is only half the battle — the real challenge for a bank is **responding** to it fast, consistently, and with controls a regulator will sign off on. How do you take a flagged transaction and drive it all the way to a filed Suspicious Activity Report, automatically, while keeping customer data secure, classified, and inside your compliance boundary the whole time?

In this session we build exactly that: a **governed, audit-ready AML response system on Power Automate**, tightly integrated with the Microsoft cloud for data and security. We'll watch a suspicious transaction flow end-to-end: detection in **Microsoft Fabric**, enrichment via sanctions/PEP connectors from the **1,400+ Power Platform ecosystem**, **Microsoft Purview** sensitivity labels and DLP applied automatically, a **least-privilege Entra ID** identity for every action, a human approval gate in **Microsoft Teams**, and an immutable case + audit trail in **SharePoint/Dataverse**.

AI adds real value along the way — **AI Builder and Copilot** help draft the SAR narrative, summarise the case, and extract fields from KYC documents — working on data that's already classified and protected, with every decision and action captured in a structured, observable, reversible flow. The result is an AML response engine that's automated *and* explainable: one your CISO, your compliance officer, and your regulator can all stand behind.

**Expect:** a live build, a real banking case study, the architecture diagrams, and a downloadable solution blueprint.

---

## Why this is original (meets the 50%+ new-material bar)

- **Never delivered before.** This is a brand-new session built specifically for ELUAE26.
- **Response, not just detection.** Most AML talks stop at "we flagged it." This one shows the full automated *response* lifecycle — enrichment, scoring, approval, SAR generation, filing, audit — which is where banks actually struggle.
- **A real banking artifact, built live.** Grounded in an actual AML investigation system, the session shows a working end-to-end response engine assembled on the Power Platform, not slideware.
- **A reusable "secure-by-design" data pattern** using Purview sensitivity labels + DLP enforced *inside* Power Automate, so sensitive data stays classified and protected at every step — a concrete governance pattern attendees can take home.

---

## The core argument (the spine of the talk)

1. **Response is where the value is.** Detection tools are everywhere; the bottleneck is turning a flagged alert into a consistent, timely, well-documented action. That's what we automate.
2. **The Microsoft cloud gives you security and compliance by default.** Running response inside the Microsoft trust boundary means data residency, classification, DLP, identity, and auditability are built in — not bolted on.
3. **Power Automate is the orchestration layer that ties it together.** Structured triggers + actions + approvals, running under a **least-privilege Entra ID identity**, with deep integration into Fabric, Purview, SharePoint, Dataverse, and Office 365 — plus 1,400+ connectors to reach core banking, sanctions lists, and SWIFT-adjacent systems.
4. **AI accelerates the human.** AI Builder and Copilot draft the SAR narrative, summarise a case, and extract fields from a KYC PDF — speeding up the analyst while every action stays captured, observable, and reversible in the flow.

> The takeaway line: **"Detect anywhere — but respond on a platform that's secure, governed, and auditable by design."**

---

## Live Demo — end-to-end AML response (the centrepiece, ~18–20 min)

A simulated structuring scenario (multiple AED 9,500 deposits — just below the AED 10k reporting threshold), run live:

1. **Detect** — A suspicious pattern surfaces in **Microsoft Fabric**; **Data Activator (Reflex)** fires the Power Automate flow (no human polling, no agent loose on the data lake).
2. **Enrich** — The flow calls sanctions / PEP / geo-risk **connectors** (representing any of the 1,400+), and pulls the customer case record from **Dataverse** with row-level security.
3. **Classify & protect** — **Microsoft Purview** sensitivity labels are read; a **DLP** step classifies and protects sensitive fields in-flow. *This is where we show data stays secure and compliant at every step.*
4. **Score** — Explainable risk rules run in the flow (transparent, examiner-friendly), with an AI Builder model contributing an additional signal.
5. **Assist with AI** — **AI Builder / Copilot** drafts the SAR narrative from the protected case data, accelerating the analyst's work.
6. **Human-in-the-loop** — An **Adaptive Card** lands in **Microsoft Teams**: the compliance officer sees evidence, risk score, and the drafted narrative, then **Approves / Rejects / Escalates**. Nothing files without a human.
7. **Act & record** — On approval: generate the SAR document into **SharePoint** (with retention/immutability labels), write the **immutable audit trail**, notify stakeholders, and stage the regulatory submission.
8. **Show governance** — We open the **flow run history** and the **audit log** to show every step is observable, reversible, and attributable to a least-privilege **Entra ID** identity — the artifacts an auditor actually asks for.

*Backup:* a recorded run of every step in case live connectivity fails.

---

## Detailed Agenda (50 minutes)

| Time | Segment | Content |
|------|---------|---------|
| 0:00–0:04 | **The hook** | Detection is solved; *response* is the real challenge. What a regulator-ready AML response looks like. |
| 0:04–0:10 | **The requirements** | Data residency, classification, identity, auditability — what UAE AML/CFT and the FATF risk-based approach actually require. |
| 0:10–0:16 | **The platform story** | Why Power Automate + the Microsoft cloud is the right foundation for secure, governed response. |
| 0:16–0:22 | **Architecture** | The Microsoft trust boundary: Fabric, Purview, Entra ID/PIM, Dataverse, SharePoint, Office 365, connectors — and where AI fits in. |
| 0:22–0:42 | **LIVE DEMO** | Full end-to-end AML response (8 steps above). |
| 0:42–0:47 | **Patterns to take home** | Least-privilege identity, in-flow Purview/DLP protection, HITL approval cards, immutable audit, scoping AI effectively. |
| 0:47–0:50 | **Takeaways + Q&A** | Blueprint download, decision checklist, where AI *does* belong. |

---

## Key Takeaways (what attendees leave with)

1. A clear blueprint for an **automated, governed AML response system** built on Power Automate and the Microsoft cloud.
2. A reusable **secure-by-design data pattern**: Purview labels + DLP applied inside Power Automate so sensitive data stays classified and protected end-to-end.
3. A working **AML response flow** — detection → enrichment → scoring → HITL approval → SAR generation → immutable audit — mapped to Microsoft services.
4. Concrete **governance artifacts** examiners ask for, and how the Power Platform produces them by default (run history, audit trail, least-privilege identity).
5. Practical guidance on **where AI adds the most value in AML** — narrative drafting, summarisation, document extraction — and how to integrate it cleanly.

---

## Unique angles tailored to Banking / Financial Institutions

- **Structuring & smurfing detection → governed response** (the AED 9,500 below-threshold scenario), not just detection.
- **SAR (Suspicious Activity Report) lifecycle automation** with a mandatory human approval gate — aligned to UAE FIU expectations.
- **Sanctions / PEP / watchlist screening** via connectors, with results written to an auditable case record.
- **Least-privilege over core banking:** the flow acts through a scoped Entra ID service principal + PIM, so every action runs with exactly the rights it needs and no more.
- **Data sovereignty by design:** customer data stays inside the Microsoft compliance boundary and the correct region, classified and protected via Purview at every step.
- **Examiner-ready by design:** every run is a diagrammable, versioned, reversible control.

---

## Target Audience & Level

- **Who:** Compliance & RegTech leaders, banking IT architects, security/data-governance teams, Power Platform makers, CISOs/CIOs, and developers building in regulated industries.
- **Level:** Intermediate (200–300). Conceptually accessible to business leaders; technically concrete for makers and architects.
- **Prerequisites:** Familiarity with the Microsoft cloud helps but isn't required; no Power Automate experience assumed.

---

## What I'll provide attendees

- The reference architecture diagram (PDF).
- A design checklist for secure, governed automation in regulated environments.
- A solution blueprint outline (triggers, connectors, Purview/DLP step, approval pattern, audit pattern).

---

## Speaker Bio (template — please edit)

*Swapnil Bandwal* is a [your role] focused on AI and automation in regulated industries. He built an AI-powered AML investigation system for banking and works on the practical, governance-first side of applying Microsoft AI and the Power Platform where data sovereignty and compliance are non-negotiable. [Add: certifications, community involvement, prior speaking, LinkedIn.]

*Suggested one-liner:* "I help banks get the value of AI in financial-crime fighting without giving up control of their data."

---

## Logistics / Requirements

- **A/V:** Standard projector + audio. I present from my own laptop.
- **Connectivity:** Stable Wi-Fi preferred for the live demo; a full recorded fallback is prepared.
- **Demo tenant:** Microsoft 365 / Power Platform demo tenant with sample (synthetic) banking data — no real customer data is used.

---

## Workshop Option (120-minute lab) — if the committee prefers hands-on

**Title:** *Build It Yourself: A Governed AML Response Flow on the Power Platform*

Attendees build a slimmed-down version of the demo in their own/lab tenant:
1. Trigger from a Dataverse/SharePoint "alert" record.
2. Add an enrichment connector (mock sanctions API).
3. Insert a DLP/masking step before any AI Builder call.
4. Generate a SAR draft with AI Builder from masked data.
5. Add a Teams Adaptive Card approval gate.
6. Write an immutable audit entry and inspect the run history.

**Deliverable:** a working, governance-first AML response flow each attendee keeps.

---

## Submission checklist (organizer criteria → how this meets them)

- [x] **Original & ≥50% new** — net-new session; live build of a real banking AML response system.
- [x] **Technical & practical** — full live build, real banking case study, downloadable blueprint, actionable patterns.
- [x] **Clear track fit** — Data & Security primary; AI & Copilot secondary; banking business case.
- [x] **Audience match** — IT pros, developers, CTOs/CIOs/business leaders.
- [x] **Distinct & innovative** — focuses on the automated *response* lifecycle with security and governance built in, not just detection.
