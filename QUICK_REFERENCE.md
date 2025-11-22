# Quick Scoring Reference Card

**Keep this open while scoring ideas**

---

## 13 Criteria Quick Guide

### ⚡ Speed (45% weight)

| # | Criterion | Direction | Quick Score |
|---|-----------|-----------|-------------|
| 1 | **Time_To_Market** (25%) | ⬇️ Lower | 10=2wks, 7=1mo, 5=3mo, 3=6mo |
| 2 | **Technical_Feasibility** (10%) | ⬆️ Higher | 10=start today, 7=1 framework, 5=major learning |
| 3 | **Resource_Requirements** (10%) | ⬇️ Lower | 10=<$5K, 7=$10K, 5=$30K, 3=$100K |

### 💰 Revenue (25% weight)

| # | Criterion | Direction | Quick Score |
|---|-----------|-----------|-------------|
| 4 | **Revenue_Potential** (12%) | ⬆️ Higher | 10=$500K, 7=$100K, 5=$50K, 3=$10K (year 1) |
| 5 | **Customer_Acquisition_Cost** (8%) | ⬇️ Lower | 10=<$100, 7=$500, 5=$2K, 3=$10K |
| 6 | **Market_Readiness** (5%) | ⬆️ Higher | 10=searching today, 7=exists, 5=emerging, 3=doesn't exist |

### 🛡️ Defensibility (20% weight)

| # | Criterion | Direction | Quick Score |
|---|-----------|-----------|-------------|
| 7 | **Competition_Level** (7%) | ⬇️ Lower | 10=0 competitors, 7=3-5, 5=10-20, 3=50+ |
| 8 | **Differentiation** (6%) | ⬆️ Higher | 10=proprietary tech, 7=novel combo, 5=niche, 3=copycat |
| 9 | **Strategic_Fit** (7%) | ⬆️ Higher | Infra(0-4) + Portfolio(0-3) + Skills(0-3) = 0-10 |

### 🎯 Execution (10% weight)

| # | Criterion | Direction | Quick Score |
|---|-----------|-----------|-------------|
| 10 | **Team_Expertise** (5%) | ⬆️ Higher | 10=built before, 7=3yrs domain, 5=new, 3=no exp |
| 11 | **Regulatory_Compliance** (3%) | ⬇️ Lower | 10=none, 7=SOC2, 5=HIPAA, 3=FDA |
| 12 | **Exit_Potential** (2%) | ⬆️ Higher | 10=5+ acquirers, 7=2-3, 5=maybe, 3=unlikely |

### 🚀 Nice-to-Have (5% weight)

| # | Criterion | Direction | Quick Score |
|---|-----------|-----------|-------------|
| 13 | **Scalability** (5%) | ⬆️ Higher | 10=pure SaaS, 7=software+support, 5=hybrid, 3=consulting |

---

## Score Meanings

| Score | Label | Use When |
|-------|-------|----------|
| 10 | Exceptional | Best possible, top 5% |
| 9 | Excellent | Top 10% |
| 8 | Very Good | Top 25% |
| 7 | Good | Above average |
| 6 | Slightly Above | Better than half |
| 5 | Average | Middle of the pack |
| 4 | Slightly Below | Worse than half |
| 3 | Below Average | Bottom 25% |
| 2 | Poor | Bottom 10% |
| 1 | Worst | Worst possible |

**CRITICAL:** Use the FULL 1-10 range. Not everything is 7-10!

---

## Hard Constraints (Fail Fast Strategy)

- **Time_To_Market > 3 months** → Score ≤4 (fails constraint)
- **CAC > $5K** → Score ≤3 (enterprise sales too slow)
- **Regulatory heavy** (HIPAA, FDA) → Score ≤4 (too slow)

---

## Markdown Format

```markdown
#### Criterion_Name (weight%)
**Description** (Higher/Lower is better)
- **Score:** X/10
- **Estimate:** (optional: $, months, etc.)
- **Notes:** Why this score?
```

---

## Export & Run

```bash
# 1. Export from Obsidian
cd ~/Desktop/BusinessIdeas
./export_to_json.py

# 2. Copy to agent
cp rrecktek_business_ideas_v2.json /mnt/nvme/dev/20251019a/crewai-decision/input/

# 3. Run TOPSIS
curl -X POST http://192.168.1.134:8085/job \
  -d '{"input_file": "rrecktek_business_ideas_v2.json", "preset": "fail_fast"}'

# 4. View results
curl http://192.168.1.134:8085/status | jq .last_analysis.top_10_ideas
```

---

## Common Mistakes

❌ Clustering at 7-10 (no differentiation)
❌ Confusing TAM with Revenue_Potential
❌ Being too optimistic on Time_To_Market
❌ Not using notes fields

✅ Use full 1-10 range
✅ Be brutally honest
✅ Add 50% buffer to estimates
✅ Explain every score in notes

---

**Full Details:** See `SCORING_GUIDE.md` and `WORKFLOW.md`
