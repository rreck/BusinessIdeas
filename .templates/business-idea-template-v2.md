---
id:
name:
market_segment:
status: to-score
created: {{date:YYYY-MM-DD}}
criteria_version: 1763834461
---

# {{title}}

**Created:** {{date:MMMM DD, YYYY}}

**Market Segment:** [[]]
**ID:**

## 💡 Detailed Description

**What It Is:**


**How It Works:**


**Why It Matters:**


**Market Opportunity:**


## 🎯 Decision Criteria (v2 - Fail Fast Strategy)

**Instructions:** Use FULL 1-10 range. Be honest. Low scores are OK.

### Speed Criteria (45% weight)

#### Time_To_Market (25%) - MOST IMPORTANT
**Months to launch MVP** (Lower is better, max 3 months)
- **Score:** /10
- **Estimate:** ___ months
- **Notes:**

**Scoring Guide:**
- 10 = Can launch in 1-2 weeks
- 7-9 = 1 month to launch
- 4-6 = 2-3 months
- 1-3 = 4+ months (fails hard constraint)

#### Technical_Feasibility (10%)
**Can this be built with current tech/skills?** (Higher is better)
- **Score:** /10
- **Notes:**

**Scoring Guide:**
- 10 = Can start coding today, no blockers
- 7-9 = Have 80% of skills, minor learning needed
- 4-6 = Need to learn new frameworks/tools
- 1-3 = Major technical unknowns, R&D required

#### Resource_Requirements (10%)
**Capital + time needed** (Lower is better)
- **Score:** /10
- **Estimate:** $___
- **Notes:**

**Scoring Guide:**
- 10 = <$5K, solo project
- 7-9 = $5-20K, 1-2 people
- 4-6 = $20-50K, small team
- 1-3 = $50K+, requires hiring/fundraising

---

### Revenue Criteria (25% weight)

#### Revenue_Potential (12%)
**Realistic revenue YOU can capture** (Higher is better)
- **Score:** /10
- **Year 1 Target:** $___
- **Notes:**

**Scoring Guide:**
- 10 = $500K+ ARR achievable in year 1
- 7-9 = $100-500K ARR in year 1
- 4-6 = $25-100K ARR in year 1
- 1-3 = <$25K ARR in year 1

#### Customer_Acquisition_Cost (8%)
**Cost to acquire each customer** (Lower is better)
- **Score:** /10
- **Estimated CAC:** $___
- **Channel:**
- **Notes:**

**Scoring Guide:**
- 10 = Self-serve, viral, <$100 CAC (developer tools, APIs)
- 7-9 = Content marketing, SEO, $100-500 CAC
- 4-6 = Outbound sales, $500-2K CAC
- 1-3 = Enterprise sales, 6+ month cycles, $5K+ CAC

#### Market_Readiness (5%)
**Market maturity and willingness to adopt NOW** (Higher is better)
- **Score:** /10
- **Notes:**

**Scoring Guide:**
- 10 = Customers actively searching for this solution today
- 7-9 = Market exists, some education needed
- 4-6 = Emerging market, significant education required
- 1-3 = Market doesn't exist yet, must create demand

---

### Defensibility Criteria (20% weight)

#### Competition_Level (7%)
**Number/strength of competitors** (Lower is better)
- **Score:** /10
- **Main Competitors:**
- **Notes:**

**Scoring Guide:**
- 10 = No direct competitors, blue ocean
- 7-9 = 1-3 competitors, fragmented market
- 4-6 = 5-10 competitors, some dominant players
- 1-3 = Saturated market (CRM, project management)

#### Differentiation (6%)
**How unique is your approach?** (Higher is better)
- **Score:** /10
- **Key Differentiator:**
- **Notes:**

**Scoring Guide:**
- 10 = Unique technology/approach, 2+ year lead
- 7-9 = Novel combination, hard to replicate quickly
- 4-6 = Better UX/pricing than competitors
- 1-3 = Me-too product, easy to copy

#### Strategic_Fit (7%)
**Uses existing infrastructure + complements portfolio + builds desired expertise** (Higher is better)
- **Score:** /10
- **Existing Assets:**
- **Portfolio Synergy:**
- **Skills Built:**
- **Notes:**

**Scoring Guide:**
- 10 = Uses 80%+ existing infrastructure, strong portfolio synergy
- 7-9 = Leverages some existing assets
- 4-6 = Builds on current expertise but new infrastructure
- 1-3 = Completely new domain, no asset reuse

---

### Execution Criteria (10% weight)

#### Team_Expertise (5%)
**Team's capability in this domain** (Higher is better)
- **Score:** /10
- **Relevant Experience:**
- **Notes:**

**Scoring Guide:**
- 10 = Built this exact thing before, domain expert
- 7-9 = 3+ years in adjacent domain
- 4-6 = General skills applicable, no domain expertise
- 1-3 = No relevant experience, steep learning curve

#### Regulatory_Compliance (3%)
**Legal/compliance complexity** (Lower is better)
- **Score:** /10
- **Key Regulations:**
- **Notes:**

**Scoring Guide:**
- 10 = No regulatory requirements (dev tools, APIs)
- 7-9 = Standard business compliance (GDPR, etc.)
- 4-6 = Industry-specific regs (PCI, SOC2)
- 1-3 = Heavy regulation (HIPAA, fintech, FDA)

#### Exit_Potential (2%)
**Likelihood of acquisition/merger** (Higher is better)
- **Score:** /10
- **Potential Acquirers:**
- **Notes:**

**Scoring Guide:**
- 10 = 5+ obvious strategic buyers (Datadog for monitoring)
- 7-9 = 2-3 potential acquirers
- 4-6 = 1 potential acquirer
- 1-3 = No clear acquisition path

---

### Nice-to-Have Criterion (5% weight)

#### Scalability (5%)
**Ability to grow without proportional cost increases** (Higher is better)
- **Score:** /10
- **Notes:**

**Scoring Guide:**
- 10 = Pure SaaS, zero marginal cost (API, developer tools)
- 7-9 = Software + light services
- 4-6 = Services-heavy, linear scaling
- 1-3 = Consulting, time-for-money

---

## 📊 Criteria Summary

**Auto-calculate after scoring:**

```dataview
TABLE WITHOUT ID
  Time_To_Market as "Time_To_Market",
  Technical_Feasibility as "Technical_Feasibility",
  Resource_Requirements as "Resource_Requirements",
  Revenue_Potential as "Revenue_Potential",
  Customer_Acquisition_Cost as "Customer_Acquisition_Cost",
  Market_Readiness as "Market_Readiness",
  Competition_Level as "Competition_Level",
  Differentiation as "Differentiation",
  Strategic_Fit as "Strategic_Fit",
  Team_Expertise as "Team_Expertise",
  Regulatory_Compliance as "Regulatory_Compliance",
  Exit_Potential as "Exit_Potential",
  Scalability as "Scalability"
WHERE file = this.file
```

---

## ✅ Review Checklist

- [ ] All 13 criteria scored
- [ ] Used full 1-10 range (not clustering at 7-10)
- [ ] Time_To_Market ≤ 3 months (hard constraint)
- [ ] Reviewed against fail_fast strategy
- [ ] Ready for TOPSIS analysis

**Decision:**
- [ ] Keep - High Priority
- [ ] Keep - Medium Priority
- [ ] Keep - Low Priority
- [ ] Remove - Does not fit fail_fast strategy
- [ ] Needs Research

**Next Steps:**


**Notes:**

