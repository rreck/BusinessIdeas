# Curated Idea Workflow

**Goal:** Polish and compare your best ideas (not all 86), using fail-fast strategy.

---

## 📁 Directory Structure

```
~/Desktop/BusinessIdeas/
├── store/          # All 86 ideas (archive/reference - read-only)
├── score/          # Current idea being polished (1 at a time)
├── completed/      # Fully scored, polished ideas (ready for TOPSIS)
├── .templates/     # Obsidian templates
├── QUICK_REFERENCE.md
├── SCORING_GUIDE.md
├── next_idea.py
└── export_to_json.py
```

---

## 🔄 Workflow (5 Steps)

### 1. Pick an Idea to Polish

```bash
cd ~/Desktop/BusinessIdeas
./next_idea.py
```

**Interactive menu:**
- **Option 1:** Browse ideas by category (from store/)
- **Option 2:** Search for idea by name/keyword
- **Option 3:** Create brand new idea from scratch
- View current status (completed vs available)
- Pick one idea → copies to `score/`

**Only 1 idea in score/ at a time** (forces focus)

---

### 1a. Browse by Category (Option 1)

Shows all 86 ideas organized by category:
- Agent Infrastructure (18 ideas)
- Healthcare (12 ideas)
- FinTech (8 ideas)
- etc.

Pick category → see ideas → select one

---

### 1b. Search (Option 2)

Search by name or keyword:
```
Search (name/keyword): monitoring

✅ Found 3 idea(s):
    1. [Agent Infrastructure] Agent Performance Analytics Dashboard
    2. [Agent Infrastructure] Agent Monitoring Platform
    3. [DevOps] Custom Metrics & Alerting

Select idea #: 2
```

**Search tips:**
- Searches in idea name + category
- Case-insensitive
- Partial matches work (e.g., "agent", "health", "api")

---

### 1c. Create New Idea (Option 3)

Create a brand new idea from scratch:

```
✨ Create New Business Idea

Idea Name: AI-Powered Code Review Assistant

📁 Choose category:
    1. Agent Infrastructure
    2. Healthcare
    3. FinTech
    ...
   12. Other

Category #: 1

✅ Created new idea!
   📝 AI-Powered Code Review Assistant
   📁 score/new-1732312345-ai_powered_code_review.md
   📂 Category: Agent Infrastructure
```

**What happens:**
- Uses template with all 13 criteria
- Created directly in `score/` (ready to fill out)
- Auto-generates ID and timestamp
- When complete, moves to `completed/` like other ideas

---

### 2. Polish & Score in Obsidian

**Open in Obsidian:**
- `score/<your-idea>.md` (left pane)
- `QUICK_REFERENCE.md` (right pane)

**Tasks:**
- ✅ Polish the description (make it compelling)
- ✅ Score all 13 criteria using QUICK_REFERENCE
- ✅ Add estimates (months, $, etc.)
- ✅ Justify each score in notes
- ✅ Use full 1-10 range (be honest!)

**Takes ~10-15 min per idea**

---

### 3. Mark as Complete

```bash
./next_idea.py
# Choose option 2: "Mark current as complete"
```

This moves the idea from `score/` → `completed/`

---

### 4. Repeat Until You Have Your Curated Set

**How many ideas to curate?**
- Minimum: **10-15** (enough for meaningful comparison)
- Sweet spot: **20-30** (good diversity, manageable)
- Maximum: All 86 (if you want comprehensive comparison)

**Recommended approach:**
1. Start with top 10 from old TOPSIS analysis
2. Add 5-10 "dark horse" ideas you like
3. Add 5 ideas from different categories for diversity

**Total: ~20-25 curated, polished ideas**

---

### 5. Export & Run TOPSIS

```bash
# Export completed ideas to JSON
./export_to_json.py

# Output: rrecktek_business_ideas_v2.json

# Copy to agent
cp rrecktek_business_ideas_v2.json \
   /mnt/nvme/dev/20251019a/crewai-decision/input/

# Run TOPSIS with fail_fast preset
curl -X POST http://192.168.1.134:8085/job \
  -H "Content-Type: application/json" \
  -d '{
    "input_file": "rrecktek_business_ideas_v2.json",
    "preset": "fail_fast"
  }'

# View results
curl http://192.168.1.134:8085/status | jq '.last_analysis.top_10_ideas'
```

---

## 🎯 Quick Commands

### Check Status
```bash
./next_idea.py status
```

Shows:
- Currently scoring: X
- Completed: Y
- Available in store: Z

### List Completed
```bash
./next_idea.py list
```

### Mark Current Complete (from terminal)
```bash
./next_idea.py complete
```

### Export Completed to JSON
```bash
./export_to_json.py
```

---

## 💡 Curation Strategy

### Option A: Top Performers
Start with your old TOPSIS top 10:
1. Agent Performance Analytics Dashboard
2. Agent Monitoring & Observability Platform
3. IoT Sensor Data Publication
4. Custom Metrics & Alerting
5. (etc.)

**Why:** Already validated by previous analysis

---

### Option B: Category Diversity
Pick 2-3 best from each category:
- Agent Infrastructure (3 ideas)
- Healthcare (3 ideas)
- FinTech (2 ideas)
- DevOps (2 ideas)
- etc.

**Why:** Ensures portfolio diversification

---

### Option C: Strategic Themes
Group by strategic fit:
- **Quick Wins** (≤1 month, low resource)
- **Infrastructure Plays** (leverage existing stack)
- **High Revenue** (>$100K year 1 potential)
- **Strategic Exits** (5+ obvious acquirers)

**Why:** Aligns with different scenarios

---

## 📊 Example Session

```bash
$ ./next_idea.py

======================================================================
📊 Curated Idea Scoring Status
======================================================================

📝 Currently Scoring: (none)

✅ Completed & Polished: 0

📦 Available in Store: 86

📁 By Category:
   Agent Infrastructure: 18 ideas
   Analytics: 3 ideas
   Data-API: 5 ideas
   DevOps: 4 ideas
   ...

======================================================================
📋 Actions
======================================================================

1) Pick new idea to score (from store/)
2) Mark current as complete (move to completed/)
3) Discard current (move back to store/)
4) List completed ideas
5) Export completed ideas to JSON
q) Quit

Choice: 1

📁 Pick by category:
    1. Agent Infrastructure (18 ideas)
    2. Analytics (3 ideas)
    3. Data-API (5 ideas)
    ...

Category # (or 'a' for all): 1

💡 Ideas:
    1. [Agent Infrastructure] Agent Performance Analytics Dashboard
    2. [Agent Infrastructure] Agent Monitoring Platform
    3. [Agent Infrastructure] Custom Metrics & Alerting
    ...

Idea # (1-18): 1

✅ Ready to score!
   📝 Agent Performance Analytics Dashboard
   📁 score/013-agent_performance_analytics_dashboard.md

📋 Next steps:
   1. Open in Obsidian: score/013-agent_performance_analytics_dashboard.md
   2. Open QUICK_REFERENCE.md in side pane
   3. Score all 13 criteria + polish description
   4. Run: ./next_idea.py (mark complete)
```

---

## 🚀 Tips

### 1. Start Small
Don't try to score all 86 ideas. Start with 10-15 curated ones.

### 2. Batch by Theme
Score all "Agent Infrastructure" ideas in one session (similar mindset).

### 3. Use Full Range
If everything scores 7-10, you're not being honest. Spread them out.

### 4. Take Breaks
10-15 min per idea × 20 ideas = 3-5 hours total. Do 5-10 per session.

### 5. Polish Descriptions
This is your chance to refine each idea. Make them compelling.

### 6. Compare Presets
After export, run TOPSIS with all 4 presets to find robust ideas.

---

## 🆘 Common Questions

**Q: Do I need to score all 86?**
A: No! That's why this is a curation workflow. Pick 15-30 best ideas.

**Q: Can I go back and edit completed ideas?**
A: Yes, just copy from `completed/` back to `score/`, edit, and move back.

**Q: What if I'm unsure about a score?**
A: Check SCORING_GUIDE.md for detailed examples. When in doubt, be conservative.

**Q: Can I compare ideas while scoring?**
A: Yes, all ideas are still in `store/` for reference. Open side-by-side in Obsidian.

**Q: How many ideas for meaningful TOPSIS?**
A: Minimum 10, sweet spot 20-30, diminishing returns after 50.

---

**Next:** Run `./next_idea.py` to start curating!
