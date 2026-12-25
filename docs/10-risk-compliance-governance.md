# 10 · Risk, ESG & Governance

## Brand Equity & Operational Risks

| Risk | Likelihood | Impact | Mitigation Protocol |
|---|---|---|---|
| **Over-Exposure / Logo Fatigue** | Low | High | Cap print/digital frequency; strictly enforce calm editorial ratios (35–50% whitespace); zero open programmatic banners |
| **Salon Edition Stockout (*Vert Olive Douce*)** | Medium | Medium | Strict regional allocation quotas; waitlist priority with direct client advisor communication & private order-to-atelier fallback |
| **Tourism Softness in Peak Summer** | Low–Medium | Medium | Maintain **65% local resident VIC** allocation anchor so conversion does not hinge on tourist footfall |
| **Cross-Market Tone Drift** | Medium | Medium | Centralized copy deck + mandatory GitHub PR brand-review checklist before publishing any local market adaptation |
| **Secondary-Market Reseller Speculation** | Low | High | Limit Salon Edition allocations to vetted known profiles (max 1 unit per client ID per season) |

## ESG, Traceability & Craft Responsibility
- **Responsible Leather Sourcing:** Align external storytelling with verifiable, factual sustainability pillars (Leather Working Group certified tannery standards where applicable, repairability, and longevity) — **strictly avoiding vague "eco/green" buzzwords** (anti-greenwashing compliance with EU Empowering Consumers guidelines).
- **Circularity Through Permanence:** Position *Maison Care & Repair* as a quiet luxury service — extending the active lifespan of every Capucines Mini across generations.
- **Low-Waste Scenography:** Modular travertine plinths, reusable raw Belgian linen drapes, and walnut tables engineered to travel cleanly across all 10 salons rather than single-use buildouts.
- **Paper & Packaging:** FSC-certified cotton/linen invitation stock printed locally inside each European hub to cut freight emissions.

## GDPR & European Privacy Compliance
- **Explicit Double Opt-In:** Microsite concierge appointment requests require explicit, granular consent for client-advisor outreach and optional future Maison communications.
- **Data Minimization & Retention:** Collect only name, preferred house, contact channel, and colorway interest; auto-archive non-converted inquiry records after the regulatory retention period unless client consents to CRM profiling.
- **No Third-Party Cookie Retargeting:** Rely on contextual luxury media placement and first-party CRM relationships rather than intrusive cross-site tracking.

## Campaign Governance Model
- **Single Source of Truth:** All approved copy, schedules, budgets, and KPIs reside inside `data/` and `docs/` in this GitHub repository.
- **Change Control:** Market-level adaptations are requested via GitHub Issues (`.github/ISSUE_TEMPLATE/market-adaptation.yml`), built on feature branches, automatically validated by CI (`validate-and-build.yml`), and approved via Pull Request brand checklist.
- **Versioned Releases:** Milestone sign-offs (e.g., `v1.0.0-ss27`) automatically generate an immutable release bundle via `.github/workflows/release-package.yml`.
