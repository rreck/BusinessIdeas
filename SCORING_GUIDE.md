# Business Idea Scoring Guide (v2)

**Strategy:** Fail fast, antifragile, speed-prioritized

**Key Change:** Use FULL 1-10 range. Be brutally honest. Low scores are GOOD DATA.

---

## Quick Reference Card

| Score | Meaning |
|-------|---------|
| **10** | Exceptional - Best possible |
| **9** | Excellent - Top 10% |
| **8** | Very Good - Top 25% |
| **7** | Good - Above average |
| **6** | Slightly Above Average |
| **5** | Average - Middle of the pack |
| **4** | Slightly Below Average |
| **3** | Below Average - Bottom 25% |
| **2** | Poor - Bottom 10% |
| **1** | Worst possible |

---

## The 13 Criteria

### 🚀 Speed Criteria (45% total weight)

#### 1. Time_To_Market (25%) - HIGHEST PRIORITY ⚡
**Question:** How many months to launch MVP?
**Direction:** ⬇️ Lower is better (inverse scoring)

| Score | Months | Example |
|-------|--------|---------|
| 10 | 1-2 weeks | API wrapper using existing auth |
| 9 | 3-4 weeks | Simple SaaS with known stack |
| 8 | 1-2 months | Moderate complexity, some unknowns |
| 7 | 2 months | Standard web app |
| 6 | 2.5 months | Complex integrations |
| 5 | 3 months | At hard constraint limit |
| 4 | 3-4 months | **FAILS CONSTRAINT** |
| 3 | 4-6 months | **FAILS CONSTRAINT** |
| 2 | 6-12 months | **FAILS CONSTRAINT** |
| 1 | 12+ months | **FAILS CONSTRAINT** |

**Hard Constraint:** Ideas with >3 months will rank very low with fail_fast preset.

---

#### 2. Technical_Feasibility (10%)
**Question:** Can you build this with current tech/skills?
**Direction:** ⬆️ Higher is better

| Score | Description | Example |
|-------|-------------|---------|
| 10 | Can start coding TODAY, zero blockers | REST API using existing Python/Flask stack |
| 9 | 95% ready, minor library learning | Adding Prometheus metrics to existing agent |
| 8 | 80% ready, some new tools | New agent using CrewAI pattern you know |
| 7 | Need to learn 1 new framework | Learning FastAPI (from Flask) |
| 6 | Multiple new tools, clear path | Grafana dashboards + new viz library |
| 5 | Significant learning, documented well | Machine learning (with tutorials) |
| 4 | Major unknowns, fragmented docs | Blockchain integration |
| 3 | Cutting-edge tech, immature ecosystem | Quantum computing |
| 2 | Research-level difficulty | Novel AI architecture |
| 1 | Impossible with current technology | AGI, time travel |

---

#### 3. Resource_Requirements (10%)
**Question:** How much capital + time needed?
**Direction:** ⬇️ Lower is better (inverse scoring)

| Score | $ Investment | Team Size | Example |
|-------|--------------|-----------|---------|
| 10 | <$1K | Solo, nights/weekends | API product using free tier services |
| 9 | $1-5K | Solo, part-time | Simple SaaS with $50/mo hosting |
| 8 | $5-10K | Solo, full-time 1-2 months | Product with paid APIs, domains |
| 7 | $10-20K | 1-2 people, 3 months | Moderate SaaS with contractors |
| 6 | $20-30K | 2 people, 3-6 months | Complex product, some hiring |
| 5 | $30-50K | Small team, 6 months | Multi-service platform |
| 4 | $50-100K | 3-5 people, 6-12 months | Enterprise product |
| 3 | $100-250K | Team, 12 months | Heavy infrastructure |
| 2 | $250K-500K | Requires fundraising | Hardware + software |
| 1 | $500K+ | Requires Series A | Deep tech, R&D |

---

### 💰 Revenue Criteria (25% total weight)

#### 4. Revenue_Potential (12%)
**Question:** Realistic revenue YOU can capture in year 1?
**Direction:** ⬆️ Higher is better

| Score | Year 1 ARR | Example |
|-------|------------|---------|
| 10 | $500K+ | 100 customers × $5K/year or 5000 × $100 |
| 9 | $250-500K | 50 customers × $5K/year |
| 8 | $150-250K | 30 customers × $5K/year |
| 7 | $100-150K | 500 customers × $200/year |
| 6 | $75-100K | 300 customers × $250/year |
| 5 | $50-75K | 100 customers × $500/year |
| 4 | $25-50K | 100 customers × $250/year |
| 3 | $10-25K | 50 customers × $200/year |
| 2 | $5-10K | Side project revenue |
| 1 | <$5K | Hobby level |

**Note:** This is what YOU can realistically capture, not TAM.

---

#### 5. Customer_Acquisition_Cost (8%)
**Question:** Cost to acquire each paying customer?
**Direction:** ⬇️ Lower is better (inverse scoring)

| Score | CAC | Sales Cycle | Channel | Example |
|-------|-----|-------------|---------|---------|
| 10 | <$50 | Self-serve | Viral, product-led | Developer tool, API |
| 9 | $50-100 | <1 week | Content marketing | Open source → paid |
| 8 | $100-250 | 1-2 weeks | SEO, blog | SaaS tool for individuals |
| 7 | $250-500 | 2-4 weeks | Paid ads, content | SMB SaaS |
| 6 | $500-1K | 1-2 months | Outbound SDR | Mid-market B2B |
| 5 | $1-2K | 2-3 months | Sales team | Enterprise starter |
| 4 | $2-5K | 3-6 months | Enterprise sales | Complex B2B |
| 3 | $5-10K | 6-9 months | Multi-stakeholder | Enterprise software |
| 2 | $10-20K | 9-12 months | Procurement cycles | Fortune 500 |
| 1 | $20K+ | 12+ months | RFPs, pilots | Government, healthcare |

**Fail Fast Strategy:** Favor scores 7-10 (self-serve, quick cycles).

---

#### 6. Market_Readiness (5%)
**Question:** Is the market ready to buy NOW?
**Direction:** ⬆️ Higher is better

| Score | Market Maturity | Example |
|-------|-----------------|---------|
| 10 | Customers actively searching today | "Datadog alternative for AI agents" |
| 9 | Established market, high demand | API monitoring, log management |
| 8 | Growing market, increasing demand | AI observability, LLM ops |
| 7 | Market exists, moderate demand | Niche SaaS tools |
| 6 | Emerging market, some adoption | AI agent orchestration |
| 5 | Early adopters only | Novel AI applications |
| 4 | Significant education needed | Paradigm shift products |
| 3 | Market doesn't exist yet | Create new category |
| 2 | Future market (2-3 years) | Ahead of market readiness |
| 1 | Speculative, distant future | Science fiction territory |

---

### 🛡️ Defensibility Criteria (20% total weight)

#### 7. Competition_Level (7%)
**Question:** How many/strong are competitors?
**Direction:** ⬇️ Lower is better (inverse scoring)

| Score | Competitors | Market Structure | Example |
|-------|-------------|------------------|---------|
| 10 | 0 | True blue ocean | Novel AI agent monitoring approach |
| 9 | 1-2 | Nascent market | Specific niche with 1-2 players |
| 8 | 2-3 | Fragmented | Early stage, no dominant player |
| 7 | 3-5 | Competitive but open | Multiple players, room for new entrant |
| 6 | 5-10 | Crowded | Established market, differentiation needed |
| 5 | 10-20 | Very competitive | CRM-adjacent, project management-lite |
| 4 | 20-50 | Saturated | Email marketing, social media tools |
| 3 | 50-100 | Dominated market | Cloud storage, video conferencing |
| 2 | 100+ | Red ocean | Website builders, note-taking apps |
| 1 | Monopoly/Oligopoly | Google/AWS dominance | Search engines, cloud infrastructure |

---

#### 8. Differentiation (6%)
**Question:** How unique is your approach vs competitors?
**Direction:** ⬆️ Higher is better

| Score | Uniqueness | Defensibility | Example |
|-------|------------|---------------|---------|
| 10 | Proprietary tech, 2+ year lead | Patents, unique data | Novel algorithm, exclusive partnerships |
| 9 | Unique architecture, hard to copy | Technical moat | Custom AI model, specialized infrastructure |
| 8 | Novel combination, 6-12 month lead | First-mover advantage | New integration combo, unique workflow |
| 7 | Better UX, 3-6 month lead | Design, user experience | Simpler interface, better onboarding |
| 6 | Better pricing model | Business model innovation | Consumption-based vs seat-based |
| 5 | Niche focus | Target specific vertical | "X for healthcare" vs generic |
| 4 | Minor improvements | Incremental features | "Better" project management |
| 3 | Similar to existing | Easy to replicate | Standard SaaS template |
| 2 | Copycat | Obvious clone | "X but cheaper" |
| 1 | Identical | No differentiation | Exact replica of existing product |

---

#### 9. Strategic_Fit (7%)
**Question:** Infrastructure reuse + portfolio synergy + skill building?
**Direction:** ⬆️ Higher is better

**Score as sum of 3 components:**

**A. Existing Infrastructure (0-4 points)**
- 4 = Uses 80%+ existing (Prometheus, Grafana, Consul, Docker)
- 3 = Uses 50-80% existing infrastructure
- 2 = Uses 25-50% existing infrastructure
- 1 = Uses <25% existing infrastructure
- 0 = All new infrastructure

**B. Portfolio Synergy (0-3 points)**
- 3 = Strong synergy with 3+ existing projects
- 2 = Complements 1-2 existing projects
- 1 = Weak connection to portfolio
- 0 = Isolated, no synergy

**C. Skill Development (0-3 points)**
- 3 = Builds critical long-term expertise (AI, distributed systems)
- 2 = Develops valuable transferable skills
- 1 = Incremental skill building
- 0 = No new skills, repetitive work

**Total Score = A + B + C:**
- 10 = 10 points (perfect fit)
- 9 = 8-9 points
- 8 = 7 points
- 7 = 6 points
- 6 = 5 points
- 5 = 4 points
- 4 = 3 points
- 3 = 2 points
- 2 = 1 point
- 1 = 0 points

---

### 🎯 Execution Criteria (10% total weight)

#### 10. Team_Expertise (5%)
**Question:** Team's capability in this specific domain?
**Direction:** ⬆️ Higher is better

| Score | Experience | Example |
|-------|------------|---------|
| 10 | Built this exact thing before | Built monitoring SaaS for 5 years |
| 9 | 5+ years in domain, deep expertise | 5 years DevOps/monitoring experience |
| 8 | 3-5 years in domain | 3 years building agent systems |
| 7 | 1-3 years in adjacent domain | Python dev, new to AI agents |
| 6 | General software skills, no domain exp | Full-stack dev, new to monitoring |
| 5 | Transferable skills, steep learning curve | Backend dev → ML engineering |
| 4 | Minimal relevant experience | Web dev → blockchain |
| 3 | No direct experience, long learning path | Developer → biotech |
| 2 | Completely new field | Software → hardware |
| 1 | No relevant experience whatsoever | Career change, ground zero |

---

#### 11. Regulatory_Compliance (3%)
**Question:** Legal/compliance complexity?
**Direction:** ⬇️ Lower is better (inverse scoring)

| Score | Regulations | Timeline Impact | Example |
|-------|-------------|-----------------|---------|
| 10 | None | No delay | Developer tools, APIs, open source |
| 9 | Standard business (GDPR, privacy) | <1 month | B2B SaaS, CRM |
| 8 | Data residency, SOC2 | 1-3 months | Enterprise SaaS |
| 7 | Industry certs (SOC2, ISO) | 3-6 months | Security tools, analytics |
| 6 | PCI compliance | 6-9 months | Payment processing, fintech-lite |
| 5 | HIPAA-lite (patient data) | 9-12 months | Healthcare-adjacent |
| 4 | Full HIPAA, BAA required | 12-18 months | Medical records, telehealth |
| 3 | Financial regulations (FinCEN, SEC) | 18-24 months | Trading, lending, banking |
| 2 | FDA approval (medical devices) | 2-5 years | Health hardware, diagnostics |
| 1 | Heavy regulation (pharma, nuclear) | 5-10 years | Drug development, aerospace |

---

#### 12. Exit_Potential (2%)
**Question:** Likelihood of acquisition/merger?
**Direction:** ⬆️ Higher is better

| Score | Strategic Buyers | Examples |
|-------|------------------|----------|
| 10 | 5+ obvious acquirers | Monitoring tools → Datadog, New Relic, Splunk, Dynatrace, AppDynamics |
| 9 | 3-4 clear acquirers | AI tools → OpenAI, Anthropic, Google, Microsoft |
| 8 | 2-3 potential acquirers | DevOps tools → GitLab, GitHub, Atlassian |
| 7 | 1-2 strategic buyers | Niche SaaS → larger competitor |
| 6 | 1 potential acquirer | Specific vertical tool → industry leader |
| 5 | Possible but unclear | Generic SaaS → PE firms |
| 4 | Low likelihood | Commoditized tools |
| 3 | Very unlikely | Lifestyle businesses |
| 2 | No clear path | Non-strategic assets |
| 1 | Not acquirable | Services, consulting |

**Examples of strong acquirers:**
- **Monitoring/Observability:** Datadog, New Relic, Splunk, Dynatrace
- **AI/ML:** Anthropic, OpenAI, Google, Microsoft, AWS
- **DevOps:** GitLab, GitHub, Atlassian, HashiCorp
- **Security:** Palo Alto, CrowdStrike, Okta
- **Data:** Snowflake, Databricks, MongoDB

---

### 🚀 Nice-to-Have (5% weight)

#### 13. Scalability (5%)
**Question:** Can it grow without proportional cost increases?
**Direction:** ⬆️ Higher is better

| Score | Model | Marginal Cost | Example |
|-------|-------|---------------|---------|
| 10 | Pure API/SaaS | ~$0 per user | Stripe, Twilio, developer APIs |
| 9 | Software, minimal infra | <$1 per user | Analytics SaaS, monitoring |
| 8 | SaaS + some support | $5-10 per user | B2B SaaS with onboarding |
| 7 | Software + light services | $10-25 per user | Managed services, concierge onboarding |
| 6 | Software + moderate services | $25-50 per user | Implementation services |
| 5 | Hybrid software/services | $50-100 per user | Consulting + software |
| 4 | Services-heavy | $100-250 per user | Custom development |
| 3 | Professional services | $250-500 per user | Integration services |
| 2 | Consulting | $500-1000 per user | Time-for-money, small leverage |
| 1 | Pure labor | $1000+ per user | Hourly consulting, no leverage |

---

## Scoring Workflow in Obsidian

### Step 1: Score Each Idea
1. Open idea markdown file
2. Fill in score for each of 13 criteria
3. Use scoring guides above
4. Add notes/estimates for each
5. Check "All 13 criteria scored" in review checklist

### Step 2: Export to JSON
```bash
cd ~/Desktop/BusinessIdeas
python3 export_to_json.py
```

This generates: `rrecktek_business_ideas_v2.json`

### Step 3: Run TOPSIS Analysis
```bash
# Copy to agent input
cp rrecktek_business_ideas_v2.json /path/to/crewai-decision/input/

# Run with fail_fast preset
curl -X POST http://192.168.1.134:8085/job \
  -H "Content-Type: application/json" \
  -d '{"input_file": "rrecktek_business_ideas_v2.json", "preset": "fail_fast"}'

# View results
curl http://192.168.1.134:8085/status | jq .last_analysis.top_10_ideas
```

---

## Common Mistakes to Avoid

### ❌ Clustering Scores at 7-10
**Problem:** "Everything is good!" - no differentiation
**Solution:** Force yourself to use 1-6 range. Not all ideas are above average.

### ❌ Confusing TAM with Revenue_Potential
**Problem:** "Market is $5B" → scores 10
**Solution:** Ask "What can I realistically capture in year 1?" → $100K → score 7

### ❌ Ignoring Hard Constraints
**Problem:** Scoring 4-month project as 7/10 on Time_To_Market
**Solution:** With fail_fast preset, >3 months = automatic low ranking

### ❌ Being Too Optimistic
**Problem:** "I can build this in 2 weeks!" (never happens)
**Solution:** Add 50% buffer to estimates. Be realistic.

### ❌ Not Using Notes Fields
**Problem:** Score of "6" with no context
**Solution:** Always explain WHY you scored it that way

---

## Validation Checklist

Before exporting to JSON:

- [ ] Used full 1-10 range across all 86 ideas (not clustering)
- [ ] Time_To_Market: Ideas >3 months scored ≤4
- [ ] Revenue_Potential: Based on realistic year 1 capture, not TAM
- [ ] Customer_Acquisition_Cost: Verified against actual channels
- [ ] Strategic_Fit: Calculated as Infrastructure + Portfolio + Skills
- [ ] All scores have notes/justifications
- [ ] At least 20 ideas scored below 5 on SOME criteria
- [ ] Top 10 ideas all have Time_To_Market ≤ 3 months

---

**Next:** Create `export_to_json.py` script to extract scores from all markdown files.
