# Decision Criteria Configuration

This file defines the criteria used to evaluate and rank business ideas using TOPSIS analysis.

**Quick Links:** [[README]] | [[OVERVIEW_REPORT]] | [[VISUALIZATIONS]]

---

## Current Criteria (16 total)

Each idea is scored 1-10 on these criteria. You can edit weights, add new criteria, or remove criteria below.

![Criteria Weights and Variance](assets/visualizations/criteria_weights_variance.png)

**Left chart:** Current weights (all equal at 1.0)
**Right chart:** Variance - how well each criterion differentiates ideas
**Colors:** 🟢 High variance (good) | 🟠 Medium | 🔴 Low variance (not differentiating)

| # | Criterion | Weight | Higher is Better? | Description |
|---|-----------|--------|-------------------|-------------|
| 1 | Market_Size | 1.0 | ✅ Yes | Size of total addressable market (TAM) |
| 2 | Revenue_Potential | 1.0 | ✅ Yes | Expected revenue and profitability |
| 3 | Initial_Investment | 1.0 | ❌ No | Capital required to start (lower is better) |
| 4 | Time_To_Market | 1.0 | ❌ No | Months to launch MVP (lower is better) |
| 5 | Competition_Level | 1.0 | ❌ No | Number and strength of competitors (lower is better) |
| 6 | Technical_Complexity | 1.0 | ❌ No | Difficulty of implementation (lower is better) |
| 7 | Scalability | 1.0 | ✅ Yes | Ability to scale without proportional cost increases |
| 8 | Social_Impact | 1.0 | ✅ Yes | Positive societal benefit |
| 9 | Regulatory_Risk | 1.0 | ❌ No | Legal/compliance challenges (lower is better) |
| 10 | Team_Expertise | 1.0 | ✅ Yes | Team's capability in this domain |
| 11 | Customer_Demand | 1.0 | ✅ Yes | Existing or latent customer need |
| 12 | Innovation_Level | 1.0 | ✅ Yes | Novelty and competitive advantage |
| 13 | Leverage_Existing_Infrastructure | 1.0 | ✅ Yes | Can reuse existing tech/resources |
| 14 | Market_Readiness | 1.0 | ✅ Yes | Market maturity and willingness to adopt |
| 15 | Discretionary_Budget_Available | 1.0 | ✅ Yes | Target customers have budget available |
| 16 | Acquisition_Exit_Ease | 1.0 | ✅ Yes | Likelihood someone will buy the company - clear strategic buyers exist (e.g., Westlaw for legal tech, Datadog for monitoring) |

---

## Overlap and Variance Analysis

### 🔴 Criteria with Some Overlap:

**Minor overlap pairs:**
1. **Market_Size ↔ Revenue_Potential** - Both measure opportunity size
2. **Customer_Demand ↔ Market_Readiness** - Both measure "do customers want this"
3. **Team_Expertise ↔ Technical_Complexity** - Often inversely related

**Recommendation:** These overlaps are minor and each still measures something distinct. Keep all.

### ⚠️ Low Variance Criteria (Not Differentiating Well):

These criteria have most ideas scoring 7-10, so they don't help differentiate:

- **Scalability** (std: 0.66) - Almost everything scores 7-10
- **Revenue_Potential** (std: 0.75) - Almost everything scores 7-10
- **Team_Expertise** (std: 0.80) - Almost everything scores 7-10
- **Market_Size** (std: 0.85) - Everything scores 6-10
- **Customer_Demand** (std: 0.84) - Almost everything scores 7-10

**Problem:** Scoring too generously! These should use the full 1-10 range.

### ✅ High Variance Criteria (Actually Doing the Work):

These criteria have ideas spread across the score range:

- **Regulatory_Risk** (std: 1.84) - Excellent differentiation
- **Acquisition_Exit_Ease** (std: 1.70) - Good differentiation
- **Market_Readiness** (std: 1.43) - Good differentiation
- **Discretionary_Budget_Available** (std: 1.41) - Good differentiation

**These 4 criteria are doing most of the ranking work!**

### Recommendations:

**Option 1: Rescore generously-scored criteria** (Best)
- Be more critical when scoring Scalability, Revenue_Potential, Team_Expertise
- Use full 1-10 range, not just 7-10

**Option 2: Adjust weights to favor high-variance criteria**
- Increase: Regulatory_Risk (2.0), Acquisition_Exit_Ease (1.5)
- Decrease: Scalability (0.5), Revenue_Potential (0.5)

**Option 3: Remove low-variance criteria**
- Not recommended - they're conceptually important even if poorly scored

---

## How Weights Work

**Weight = Importance multiplier**

- **1.0** = Normal importance (default)
- **1.5** = 50% more important than other criteria
- **2.0** = Twice as important
- **0.5** = Half as important
- **0.0** = Ignore this criterion completely

### Example Weight Adjustments:

**If you care more about FAST time to market:**
- Set `Time_To_Market` weight to **2.0**
- Set `Technical_Complexity` weight to **2.0**

**If you care more about BIG markets:**
- Set `Market_Size` weight to **2.0**
- Set `Revenue_Potential` weight to **1.5**

**If you don't care about social impact:**
- Set `Social_Impact` weight to **0.0**

---

## How to Edit Criteria

### Option 1: Change Weights

1. Open this file in edit mode (Ctrl+E)
2. Change the weight values in the table above
3. Save and run the regeneration script (see below)

### Option 2: Add New Criterion

1. Add a new row to the table above with:
   - Unique name (use underscores, no spaces)
   - Weight (start with 1.0)
   - Direction (higher or lower is better)
   - Description

2. You'll need to manually score all 86 ideas for the new criterion
   - Open each idea file
   - Add the score to the criteria rankings table

3. Run the regeneration script

### Option 3: Delete a Criterion

1. Set the criterion's weight to **0.0** in the table above
2. OR remove the row entirely
3. Run the regeneration script

---

## Regenerate Analysis with New Criteria

After editing criteria or weights, regenerate the TOPSIS rankings:

### Step 1: Update the criteria configuration

```bash
cd /mnt/nvme/dev/20251019a/crewai-decision/input
python3 update_criteria.py
```

This will:
- Read your changes from CRITERIA.md
- Update all JSON files with new weights
- Validate all ideas have scores for each criterion

### Step 2: Regenerate TOPSIS analysis

```bash
curl -X POST http://localhost:8085/job \
  -H "Content-Type: application/json" \
  -d @rrecktek_all_ideas.json
```

OR use the decision agent:

```bash
cd /mnt/nvme/dev/20251019a/crewai-decision
docker restart crewai-decision
```

### Step 3: Refresh Obsidian vault

After regeneration completes:

```bash
cd /mnt/nvme/dev/20251019a/crewai-decision/input
python3 enhance_ideas.py
```

This will update all markdown files with:
- New TOPSIS rankings
- Updated spider charts
- New criteria scores

---

## Cost/Benefit Criteria

Some criteria are "cost" (lower is better):
- ❌ Initial_Investment
- ❌ Time_To_Market
- ❌ Competition_Level
- ❌ Technical_Complexity
- ❌ Regulatory_Risk

All others are "benefit" (higher is better):
- ✅ Market_Size
- ✅ Revenue_Potential
- ✅ Scalability
- ✅ etc.

TOPSIS automatically handles this - no need to invert scores!

---

## Adding a New Criterion - Step by Step

### Example: Adding "Customer_Acquisition_Cost"

**1. Add to table above:**

| # | Criterion | Weight | Higher is Better? | Description |
|---|-----------|--------|-------------------|-------------|
| 17 | Customer_Acquisition_Cost | 1.0 | ❌ No | Cost to acquire one customer (lower is better) |

**2. Score all ideas (1-10 scale):**
- Open each idea markdown file
- Add score to criteria rankings table
- Save

**3. Update JSON files:**

```bash
cd /mnt/nvme/dev/20251019a/crewai-decision/input
python3 << 'EOF'
import json
import glob

for json_file in glob.glob('business_ideas/*.json'):
    with open(json_file, 'r') as f:
        idea = json.load(f)

    # Add new criterion with default score
    idea['criteria_scores']['Customer_Acquisition_Cost'] = 5

    with open(json_file, 'w') as f:
        json.dump(idea, f, indent=2)

print("✓ Added Customer_Acquisition_Cost to all ideas")
EOF
```

**4. Score each idea manually** (edit JSON files with actual scores)

**5. Regenerate analysis** (see steps above)

---

## Preset Weight Configurations

### Configuration 1: "Fast to Market"
Focus on quick wins with low complexity.

```
Time_To_Market: 2.0
Technical_Complexity: 2.0
Leverage_Existing_Infrastructure: 1.5
Initial_Investment: 1.5
Competition_Level: 1.0
(all others): 1.0
```

### Configuration 2: "Big Bets"
Focus on large markets with high revenue potential.

```
Market_Size: 2.0
Revenue_Potential: 2.0
Scalability: 1.5
Customer_Demand: 1.5
(all others): 1.0
```

### Configuration 3: "Acquisition Play"
Focus on building for acquisition.

```
Acquisition_Exit_Ease: 2.0
Market_Readiness: 1.5
Customer_Demand: 1.5
Time_To_Market: 1.5
(all others): 1.0
```

### Configuration 4: "Team Strengths"
Focus on what your team is best at.

```
Team_Expertise: 2.0
Leverage_Existing_Infrastructure: 2.0
Technical_Complexity: 1.5 (lower is better)
(all others): 1.0
```

---

## Notes

- **Equal weights (all 1.0)** means all criteria are equally important
- TOPSIS will normalize scores automatically
- Changing weights will change rankings - sometimes dramatically
- You can experiment with different weight configurations
- Save different configurations as CRITERIA-fast.md, CRITERIA-big-bets.md, etc.

---

## Current Configuration Summary

**Total Criteria:** 16
**All Weights:** 1.0 (equal importance)
**Benefit Criteria:** 11 (higher is better)
**Cost Criteria:** 5 (lower is better)

**Last Updated:** 2025-11-20
**Ideas Scored:** 86
**Top Ranked Idea:** [[Agent Infrastructure/013-agent_performance_analytics_dashboard|Agent Performance Analytics Dashboard]] (0.784)

---

## Quick Actions

- **Change weights** → Edit table above, run regeneration
- **Add criterion** → Add row to table, score all 86 ideas, regenerate
- **Remove criterion** → Set weight to 0.0 or delete row, regenerate
- **Test configuration** → Save as CRITERIA-test.md, regenerate, compare
- **Restore defaults** → Set all weights back to 1.0

**Need help?** See [[HOW-TO-EDIT-IDEAS]] for general editing instructions.

---

## Alternative Analysis Methods (Beyond TOPSIS)

TOPSIS is just one of many multi-criteria decision analysis (MCDA) methods. Here are alternatives:

### Popular MCDA Methods:

**1. AHP (Analytic Hierarchy Process)**
- Uses pairwise comparisons ("Is A more important than B?")
- Good for: Multiple stakeholders, checking consistency
- Complexity: Medium-High

**2. WSM/SAW (Weighted Sum Model / Simple Additive Weighting)**
- Simplest method - weighted average of normalized scores
- Good for: Quick decisions, easy to explain
- Complexity: Low

**3. PROMETHEE (Preference Ranking Organization Method)**
- Handles uncertainty and incomplete data
- Good for: Sustainability, environmental decisions
- Complexity: High

**4. ELECTRE (Elimination and Choice Translating Reality)**
- French method, handles incomparability
- Good for: Public policy, complex trade-offs
- Complexity: High

**5. Fuzzy TOPSIS / Fuzzy AHP**
- Uses fuzzy logic for subjective/uncertain criteria
- Good for: When scores are vague or expert opinions differ
- Complexity: Medium-High

### When to Use Each:

| Method | Best For | Our Use Case |
|--------|----------|--------------|
| **TOPSIS** | Clear numerical scores, fast ranking | ✅ **Current - works well** |
| **AHP** | Pairwise comparisons, multiple stakeholders | Could add for criteria weights |
| **WSM/SAW** | Simplest possible, presentations | Too simple for 16 criteria |
| **Fuzzy TOPSIS** | Subjective scores, uncertainty | Good alternative if scores vary |
| **PROMETHEE** | Partial rankings, sustainability | Overkill for our case |

### Why We Use TOPSIS:

- ✅ Handles 16 criteria efficiently
- ✅ Clear numerical scores (1-10)
- ✅ Produces simple ranking
- ✅ Handles both benefit and cost criteria
- ✅ Easy to explain and visualize
- ✅ Fast computation for 86 ideas

**Want to try a different method?** The crewai-decision agent can be reconfigured to use other MCDA methods.
