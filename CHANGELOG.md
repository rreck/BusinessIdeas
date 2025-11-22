# Changelog - Business Idea Curation System

## v2.0 - 2025-11-22

### New Features

#### 1. Search Functionality
- Search ideas by name or keyword from `next_idea.py`
- Case-insensitive, searches both name and category
- Partial matches supported
- Example: Search "agent" finds all agent-related ideas

**Usage:**
```bash
./next_idea.py
# Choose option 2: Search for idea
```

#### 2. Create New Ideas
- Create brand new ideas from scratch
- Choose from 12 predefined categories or create custom
- Uses business-idea-template-v2.md automatically
- All 13 criteria pre-populated
- Created directly in `score/` directory

**Usage:**
```bash
./next_idea.py
# Choose option 3: Create brand new idea
```

#### 3. Enhanced Workflow
- Updated menu with 7 options (was 5)
- Better organization of actions
- Search + Browse + Create all in one tool

### Directory Structure Changes

```
Before:
~/Desktop/BusinessIdeas/
├── (all 86 ideas mixed together)
└── ...

After:
~/Desktop/BusinessIdeas/
├── store/          # All 86 ideas (archive)
├── score/          # Current idea (1 at a time)
├── completed/      # Finished, scored ideas
└── ...
```

### Updated Files

**Scripts:**
- `next_idea.py` - Added search_ideas() and create_new_idea() functions
- `export_to_json.py` - Updated to scan completed/ directory only

**Documentation:**
- `README_CURATION.md` - Added search and create examples
- `CHANGELOG.md` - This file
- `QUICK_REFERENCE.md` - Quick scoring reference
- `SCORING_GUIDE.md` - Detailed 15-page guide

**Templates:**
- `.templates/business-idea-template-v2.md` - Template with 13 refined criteria

### Workflow Improvements

#### Before (v1)
- All 86 ideas visible
- Hard to focus
- Overwhelming

#### After (v2)
- Curated workflow: Pick → Polish → Complete
- Only 1 idea in `score/` at a time
- Search to find specific ideas
- Create new ideas on the fly
- Build comparison set in `completed/`

### Breaking Changes

**None** - Backward compatible with v1 ideas

### Migration Notes

All 86 original ideas moved to `store/` directory:
```bash
cd ~/Desktop/BusinessIdeas
# All ideas now in store/Healthcare, store/FinTech, etc.
```

Use `./next_idea.py` to pick ideas from store → score → completed

### Integration with TOPSIS Agent

```bash
# Export completed ideas
./export_to_json.py

# Copy to agent
cp rrecktek_business_ideas_v2.json \
   /mnt/nvme/dev/20251019a/crewai-decision/input/

# Run TOPSIS with fail_fast preset
curl -X POST http://192.168.1.134:8085/job \
  -d '{"input_file": "rrecktek_business_ideas_v2.json", "preset": "fail_fast"}'
```

---

## v1.0 - 2025-11-20

### Initial Release

- 86 business ideas in Obsidian
- Old 16-criteria TOPSIS analysis
- Basic export to JSON
- No curation workflow

### Criteria (v1 - 16 total)
- Market_Size, Revenue_Potential, Initial_Investment
- Time_To_Market, Competition_Level, Technical_Complexity
- Scalability, Social_Impact, Regulatory_Risk
- Team_Expertise, Customer_Demand, Innovation_Level
- Leverage_Existing_Infrastructure, Market_Readiness
- Discretionary_Budget_Available, Acquisition_Exit_Ease

### Issues
- Too many criteria (16)
- Low variance (everything scored 7-10)
- No clear strategy (all weights equal)
- Overwhelming to score all ideas

---

## Roadmap

### Future Enhancements

**v2.1 (Planned)**
- Batch score ideas (5 at a time)
- Compare two ideas side-by-side
- Auto-save progress (scoring_progress.json)
- Resume incomplete scoring sessions

**v2.2 (Planned)**
- AI-assisted scoring suggestions
- Import ideas from web/notes
- Export to different formats (CSV, spreadsheet)
- Visualization of completed vs. store

**v3.0 (Planned)**
- Multi-user collaboration
- Shared scoring (team decision-making)
- Comments/notes on ideas
- Version control for idea evolution

---

**Current Version:** v2.0
**Last Updated:** 2025-11-22
**Next Release:** v2.1 (TBD)
