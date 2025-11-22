# How to Edit Business Ideas

## Quick Start

1. **Open any idea file** in Obsidian (from the left sidebar folders)
2. **Press Ctrl+E** (or click the pencil icon) to enter Edit mode
3. **Scroll to the section** you want to improve
4. **Type your changes** - they save automatically
5. **Press Ctrl+E again** to return to Reading mode

---

## What You Can Edit

### ✏️ Main Sections to Improve:

#### 1. 💡 Detailed Description (BEST PLACE TO EDIT)

```markdown
## 💡 Detailed Description

**What It Is:**
[Edit this with a better explanation of the product/service]

**How It Works:**
[Edit this with more technical details, integrations, features]

**Why It Matters:**
[Edit this with stronger problem/solution fit, pain points addressed]

**Market Opportunity:**
[Edit this with better market data, TAM/SAM/SOM, pricing models]
```

**Improvement Tips:**
- Add specific numbers and metrics
- Include real competitor examples
- Mention pricing strategies ($X/month, $Y/user, etc.)
- Add customer personas
- Reference similar successful companies

---

#### 2. 🎯 Market Analysis

```markdown
## 🎯 Market Analysis

**Target Customer:** [Edit with more specific customer profile]

**Market Status:** ✅ Proven market with paying customers TODAY
```

**What to Add:**
- Company size (e.g., "Series B-D startups with 50-500 employees")
- Industry verticals (e.g., "SaaS, FinTech, HealthTech")
- Geographic focus (e.g., "North America, English-speaking markets")
- Budget ranges
- Decision makers (CTO, VP Engineering, etc.)

---

#### 3. ✅ Review Section (YOUR NOTES)

```markdown
## ✅ Review

- [x] Keep
- [ ] Remove
- [ ] Needs Research

**Priority:** High

**Notes:**
Add your own thoughts here:
- Why you like/dislike this idea
- Questions to research
- Next steps
- Risks and concerns
- People to talk to
```

---

## Editing Examples

### Example 1: Improving "What It Is"

**Before (Generic):**
```
**What It Is:**
A solution that helps companies manage their data.
```

**After (Specific):**
```
**What It Is:**
A self-service data catalog that automatically discovers, classifies, and
documents data assets across cloud databases, data warehouses, and data lakes.
Similar to Alation and Collibra but focused on mid-market companies ($10M-$100M ARR)
who can't afford enterprise data governance platforms.
```

---

### Example 2: Improving "Market Opportunity"

**Before (Vague):**
```
**Market Opportunity:**
The market is large and growing.
```

**After (Detailed):**
```
**Market Opportunity:**
The data catalog market is $2B+ annually, growing 25% YoY.
- TAM: $8B (all companies with data infrastructure)
- SAM: $2B (companies with 100-5000 employees)
- SOM: $200M (fast-growing B2B SaaS companies)

Pricing: $500-5000/month based on data sources connected
Comparable exits: Alation ($1.5B valuation), Collibra ($5.6B acquisition by Thoma Bravo)
Competition: Alation, Collibra, data.world (targeting enterprise), leaving mid-market underserved
```

---

### Example 3: Adding Competitive Analysis

Add a new section if needed:

```markdown
## 🏆 Competitive Advantages

1. **Price Point** - 60% cheaper than Alation for mid-market
2. **Time to Value** - Setup in 2 hours vs 2 weeks for enterprise tools
3. **AI-Powered** - Automatic data classification using GPT-4
4. **Integration** - Works with modern data stack (Snowflake, Databricks, Fivetran)
5. **Self-Service** - No professional services required

## 🎯 Go-to-Market Strategy

1. **Month 1-3:** Build MVP with Snowflake integration only
2. **Month 4-6:** Beta with 10 design partners (free)
3. **Month 7-9:** Launch on Product Hunt, target 50 paying customers
4. **Month 10-12:** Expand integrations (Databricks, BigQuery)
5. **Year 2:** Add Redshift, Postgres, push to 200 customers, $2M ARR
```

---

## Keyboard Shortcuts

| Action | Shortcut |
|--------|----------|
| Toggle Edit/Reading mode | `Ctrl+E` (Cmd+E on Mac) |
| Save (auto-saves) | `Ctrl+S` (force save) |
| Find in file | `Ctrl+F` |
| Quick switcher (open file) | `Ctrl+O` |
| Search all files | `Ctrl+Shift+F` |
| Command palette | `Ctrl+P` |

---

## What NOT to Edit

**❌ DON'T EDIT THESE:**

1. **Frontmatter (YAML at top)** - Leave this alone:
```yaml
---
id: 13
name: Agent Performance Analytics Dashboard
market_segment: Agent Infrastructure
agent: crewai-monitoring
existing_market: True
status: to-review
topsis_score: 0.7839
topsis_rank: 1
created: 2025-11-20
---
```

2. **Spider Chart Image Line** - Don't delete:
```markdown
![[../assets/spider_charts/013-agent_performance_analytics_dashboard.png]]
```

3. **TOPSIS Rankings Table** - This is calculated data

4. **Mind Map Code** - Unless you know Mermaid syntax

---

## Tips for Better Descriptions

### Research Sources:
- **Company websites** - Check competitors' pricing pages
- **Crunchbase** - Find funding, valuations, team size
- **G2/Capterra** - Read reviews, see customer pain points
- **LinkedIn** - Research target customer titles and companies
- **CB Insights** - Market maps and trends
- **Gartner Magic Quadrants** - See market leaders and positioning

### Questions to Answer:
1. Who is the customer? (specific as possible)
2. What problem costs them money/time today?
3. How big is that problem? (quantify it)
4. Who else solves this? (list 3-5 competitors)
5. Why are current solutions inadequate?
6. How much would customers pay? (pricing research)
7. How would you reach them? (marketing channels)
8. What's the unfair advantage? (why you'd win)

---

## Example Workflow

**Let's improve idea #13 - Agent Performance Analytics Dashboard:**

1. **Open the file** in Obsidian
2. **Press Ctrl+E** to edit
3. **Scroll to Market Opportunity section**
4. **Add this:**

```markdown
**Comparable Companies:**
- Datadog (APM): $38B market cap, $2.1B revenue
- New Relic (APM): $6.5B market cap, $850M revenue
- Elastic (Observability): $7B market cap, $1.1B revenue

**Pricing Comparison:**
- Datadog: $15-100/host/month
- New Relic: $0.30-0.75/GB ingested
- Our pricing: $50/agent/month (undercut by 60%)

**Customer Acquisition:**
- Month 1-6: Open source core, paid enterprise features
- Target: Companies running 10+ AI agents (Databricks, Anthropic, OpenAI API users)
- Channel: Product-led growth, GitHub/PyPI, AI conferences
- Goal: 100 paying customers by Month 12 = $60K MRR
```

5. **Press Ctrl+E** to save and view
6. **Repeat for other sections**

---

## Tracking Your Edits

Use the Review section to track what you've improved:

```markdown
## ✅ Review

- [x] Keep
- [ ] Remove
- [ ] Needs Research

**Priority:** High

**Notes:**
✅ 2025-11-20: Updated market opportunity with Datadog comparison
✅ 2025-11-20: Added pricing strategy and customer acquisition plan
🔲 TODO: Research Prometheus competitors
🔲 TODO: Interview 5 potential customers
🔲 TODO: Build quick landing page to test interest
```

---

## Need Help?

**Can't find a file?**
- Press `Ctrl+O` and start typing the idea name
- Or use `Ctrl+Shift+F` to search by keyword

**Markdown not rendering?**
- Make sure you're in Reading mode (Ctrl+E toggles)
- Check that images are using correct syntax: `![[path]]`

**Want to add images?**
- Paste image directly (Ctrl+V)
- Or use: `![[image-name.png]]`

**Want to link between ideas?**
- Use: `[[Other Idea Name]]`
- Creates clickable link to other idea files
