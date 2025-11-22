# Obsidian → TOPSIS Workflow

Complete workflow for scoring business ideas in Obsidian and running TOPSIS analysis.

---

## Quick Start (5 Steps)

### 1. Create New Idea (or Update Existing)

**Option A: New Idea**
```bash
# In Obsidian, use template
Cmd/Ctrl + P → "Templates: Insert template"
Select: business-idea-template-v2
```

**Option B: Update Existing Idea**
- Open existing idea markdown file
- Add the 13 criteria sections from template
- Score each criterion using SCORING_GUIDE.md

---

### 2. Score Using Full 1-10 Range

**Open:** `SCORING_GUIDE.md`

**Key rules:**
- ✅ Use FULL 1-10 range (not clustering at 7-10)
- ✅ Be brutally honest - low scores are good data
- ✅ Add notes/justifications for each score
- ✅ Check hard constraints (Time_To_Market ≤ 3 months)

**Example scoring:**

```markdown
#### Time_To_Market (25%)
**Months to launch MVP** (Lower is better)
- **Score:** 8/10
- **Estimate:** 1.5 months
- **Notes:** Have existing CrewAI pattern, just need to add monitoring endpoints
```

---

### 3. Export to JSON

```bash
cd ~/Desktop/BusinessIdeas
python3 export_to_json.py
```

**Output:**
- ✅ `rrecktek_business_ideas_v2.json` - Ready for TOPSIS
- ⚠️ `incomplete_ideas_report.json` - Ideas missing scores

**Check output:**
```bash
# See how many ideas exported
cat rrecktek_business_ideas_v2.json | jq '.metadata'

# See which ideas need scoring
cat incomplete_ideas_report.json | jq '.incomplete_ideas[] | {name, missing}'
```

---

### 4. Copy to Agent & Run Analysis

```bash
# Copy to agent input directory
cp rrecktek_business_ideas_v2.json /mnt/nvme/dev/20251019a/crewai-decision/input/

# Run with fail_fast preset (default)
curl -X POST http://192.168.1.134:8085/job \
  -H "Content-Type: application/json" \
  -d '{
    "input_file": "rrecktek_business_ideas_v2.json",
    "preset": "fail_fast"
  }'

# Check status
curl http://192.168.1.134:8085/status | jq .last_analysis
```

---

### 5. View Results

**Get top 10:**
```bash
curl http://192.168.1.134:8085/status | jq '.last_analysis.top_10_ideas'
```

**Download visualizations:**
```bash
# Rankings stored in:
# /mnt/nvme/dev/20251019a/crewai-decision/output/analysis_<timestamp>/

# View on server or copy locally
scp -r 192.168.1.134:/mnt/nvme/dev/20251019a/crewai-decision/output/analysis_* ./results/
```

**Visualizations generated:**
1. `1_ranked_bar_chart.png` - Top 20 ranked ideas
2. `2_heatmap.png` - Ideas × criteria heatmap
3. `3a_clustering_kmeans.png` - K-means clusters
4. `3b_clustering_hierarchical.png` - Dendrogram
5. `4_gaia_biplot.png` - PCA biplot
6. `5_parallel_coordinates.png` - Multi-criteria view
7. `rankings.csv` - Complete rankings with scores

---

## Comparing Strategies

Run TOPSIS with different weight presets to find robust ideas:

```bash
# 1. Fail fast (speed prioritized)
curl -X POST http://192.168.1.134:8085/job \
  -d '{"input_file": "rrecktek_business_ideas_v2.json", "preset": "fail_fast"}' \
  > results_fail_fast.json

# 2. Big bets (scale prioritized)
curl -X POST http://192.168.1.134:8085/job \
  -d '{"input_file": "rrecktek_business_ideas_v2.json", "preset": "big_bets"}' \
  > results_big_bets.json

# 3. Cash flow (revenue prioritized)
curl -X POST http://192.168.1.134:8085/job \
  -d '{"input_file": "rrecktek_business_ideas_v2.json", "preset": "cash_flow"}' \
  > results_cash_flow.json

# 4. Strategic (portfolio synergy)
curl -X POST http://192.168.1.134:8085/job \
  -d '{"input_file": "rrecktek_business_ideas_v2.json", "preset": "strategic"}' \
  > results_strategic.json

# Compare top 10 across all strategies
jq -s '.[].results.top_10_ideas[] | {preset: "fail_fast", idea: .Idea, score: .TOPSIS_Score}' results_fail_fast.json
jq -s '.[].results.top_10_ideas[] | {preset: "big_bets", idea: .Idea, score: .TOPSIS_Score}' results_big_bets.json
```

**Robust ideas** = appear in top 10 across multiple presets

---

## Iterative Refinement

### Round 1: Initial Scoring
1. Score all 86 ideas quickly (don't overthink)
2. Export → Run TOPSIS
3. Review top 20 rankings

### Round 2: Refine Top Candidates
1. Research top 20 ideas more deeply
2. Update scores based on research
3. Re-export → Re-run TOPSIS
4. Compare rankings (did they change?)

### Round 3: Sensitivity Analysis
1. Run with all 4 presets
2. Identify robust ideas (top 10 in 3+ presets)
3. Identify strategy-dependent ideas
4. Make decision based on current goals

---

## Validation Checklist

Before running TOPSIS, verify:

- [ ] All 86 ideas have complete scores (check export_to_json.py output)
- [ ] Scores use full 1-10 range across portfolio
- [ ] At least 20 ideas scored below 5 on SOME criteria
- [ ] Time_To_Market: Ideas >3 months scored ≤4
- [ ] Revenue_Potential: Based on realistic year 1 (not TAM)
- [ ] Customer_Acquisition_Cost: Verified against actual channels
- [ ] Strategic_Fit: Calculated as Infrastructure + Portfolio + Skills
- [ ] All scores have notes/justifications in markdown

---

## Common Issues & Solutions

### Issue: "No complete ideas found"
**Cause:** Scores not in markdown files
**Solution:** Check that scores are formatted as:
```markdown
#### Criterion_Name
- **Score:** 8/10
```

### Issue: "Missing N criteria"
**Cause:** Not all 13 criteria scored
**Solution:** Check `incomplete_ideas_report.json` for missing criteria

### Issue: "Invalid scores"
**Cause:** Scores outside 1-10 range
**Solution:** Fix scores in markdown, re-export

### Issue: Agent returns error
**Cause:** JSON format incorrect
**Solution:** Validate JSON:
```bash
cat rrecktek_business_ideas_v2.json | jq .
```

### Issue: All ideas ranked similarly
**Cause:** Scores clustering at 7-10 (not using full range)
**Solution:** Re-score using full 1-10 range, be more critical

---

## File Structure

```
~/Desktop/BusinessIdeas/
├── .templates/
│   └── business-idea-template-v2.md        # Template for new ideas
├── Agent Infrastructure/
│   └── 013-agent_performance_analytics.md  # Idea files
├── Healthcare/
│   └── 080-nuance_dragon_competitor.md
├── ...
├── SCORING_GUIDE.md                        # Criterion scoring reference
├── WORKFLOW.md                             # This file
├── export_to_json.py                       # Export script
├── rrecktek_business_ideas_v2.json         # Generated JSON (output)
└── incomplete_ideas_report.json            # Missing scores (output)
```

---

## Example: Scoring One Idea

Let's score "Agent Performance Analytics Dashboard":

```markdown
### Speed Criteria

#### Time_To_Market (25%)
- **Score:** 7/10
- **Estimate:** 2 months
- **Notes:** Have existing Prometheus/Grafana stack, need to add dashboards + API

#### Technical_Feasibility (10%)
- **Score:** 9/10
- **Notes:** 95% ready - know Grafana, Prometheus. Just need dashboard configs

#### Resource_Requirements (10%)
- **Score:** 8/10
- **Estimate:** $5-10K
- **Notes:** Domain, hosting, contractor for dashboard design

### Revenue Criteria

#### Revenue_Potential (12%)
- **Score:** 8/10
- **Year 1 Target:** $150K
- **Notes:** 30 customers × $5K/year (realistic B2B SaaS)

#### Customer_Acquisition_Cost (8%)
- **Score:** 7/10
- **Estimated CAC:** $500
- **Channel:** Content marketing, SEO
- **Notes:** Target DevOps engineers via technical content

#### Market_Readiness (5%)
- **Score:** 9/10
- **Notes:** APM market established, AI observability growing

### Defensibility Criteria

#### Competition_Level (7%)
- **Score:** 7/10
- **Main Competitors:** Datadog, New Relic (generic APM)
- **Notes:** 3-5 generic competitors, no AI-agent-specific tool

#### Differentiation (6%)
- **Score:** 8/10
- **Key Differentiator:** First agent-specific monitoring (not generic APM)
- **Notes:** Novel combination - agent metrics + service discovery

#### Strategic_Fit (7%)
- **Score:** 10/10
- **Existing Assets:** Prometheus, Grafana, Consul (80% infra reuse)
- **Portfolio Synergy:** Complements all CrewAI agents
- **Skills Built:** Monitoring, DevOps (core competency)
- **Notes:** Perfect fit - uses existing stack, helps all agents

### Execution Criteria

#### Team_Expertise (5%)
- **Score:** 9/10
- **Relevant Experience:** 5+ years DevOps, built monitoring systems
- **Notes:** Deep expertise in this domain

#### Regulatory_Compliance (3%)
- **Score:** 9/10
- **Key Regulations:** Standard B2B (GDPR, SOC2)
- **Notes:** No special compliance, standard SaaS

#### Exit_Potential (2%)
- **Score:** 10/10
- **Potential Acquirers:** Datadog, New Relic, Splunk, Dynatrace, AppDynamics
- **Notes:** 5+ obvious strategic buyers in APM space

### Nice-to-Have

#### Scalability (5%)
- **Score:** 9/10
- **Notes:** Pure SaaS, metrics collection scales horizontally
```

**Result:** Strong across all criteria, especially Strategic_Fit (10/10) and Exit_Potential (10/10).

---

## Next Steps After TOPSIS

1. **Review Top 10 Ideas**
   - Do they align with fail_fast strategy?
   - Any surprises?

2. **Deep Dive Top 3**
   - Customer interviews
   - Competitive analysis
   - Build quick prototype/landing page

3. **Execute on #1**
   - Validate assumption with MVP
   - Get first customer in 30 days
   - Iterate or kill quickly

4. **Portfolio Approach**
   - Start top 3 ideas simultaneously
   - Fail fast on 2, double down on 1
   - Re-run TOPSIS quarterly as learnings emerge

---

**Ready to start scoring? Open:** `SCORING_GUIDE.md`
