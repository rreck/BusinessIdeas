#!/usr/bin/env python3
"""
Manage curated idea scoring workflow

Directory structure:
- store/      - All 86 ideas (reference, read-only)
- score/      - Current idea being polished (1 at a time)
- completed/  - Fully scored, polished ideas ready for TOPSIS

Workflow:
1. Browse store/ and pick an idea to polish
2. Copy to score/ (only 1 idea at a time)
3. Polish and score all 13 criteria
4. Move to completed/
5. Repeat until you have your curated set
6. Run export_to_json.py on completed/ for TOPSIS
"""

import os
import shutil
from pathlib import Path
from datetime import datetime
import re


def find_all_ideas_in_store():
    """Find all idea markdown files in store/"""
    store_path = Path("store")
    ideas = []

    for md_file in store_path.rglob("*.md"):
        # Skip certain files
        if md_file.name in ['README.md', 'index.md']:
            continue

        # Extract idea info
        with open(md_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Try to get idea name from frontmatter or header
        name_match = re.search(r'^name:\s*(.+)$', content, re.MULTILINE)
        if name_match:
            idea_name = name_match.group(1).strip()
        else:
            header_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
            idea_name = header_match.group(1).strip() if header_match else md_file.stem

        ideas.append({
            'name': idea_name,
            'file': str(md_file),
            'relative_path': str(md_file.relative_to(store_path)),
            'category': md_file.parent.name
        })

    return sorted(ideas, key=lambda x: x['name'])


def find_completed_ideas():
    """Find ideas that are already in completed/"""
    completed_path = Path("completed")
    if not completed_path.exists():
        return []

    completed = []
    for md_file in completed_path.rglob("*.md"):
        with open(md_file, 'r', encoding='utf-8') as f:
            content = f.read()
        name_match = re.search(r'^name:\s*(.+)$', content, re.MULTILINE)
        if name_match:
            idea_name = name_match.group(1).strip()
        else:
            header_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
            idea_name = header_match.group(1).strip() if header_match else md_file.stem

        completed.append({
            'name': idea_name,
            'file': str(md_file)
        })

    return sorted(completed, key=lambda x: x['name'])


def find_current_scoring():
    """Find idea currently in score/"""
    score_path = Path("score")
    if not score_path.exists():
        return None

    for md_file in score_path.rglob("*.md"):
        with open(md_file, 'r', encoding='utf-8') as f:
            content = f.read()
        name_match = re.search(r'^name:\s*(.+)$', content, re.MULTILINE)
        if name_match:
            idea_name = name_match.group(1).strip()
        else:
            header_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
            idea_name = header_match.group(1).strip() if header_match else md_file.stem

        return {
            'name': idea_name,
            'file': str(md_file)
        }

    return None


def copy_idea_to_score(idea):
    """Copy idea from store/ to score/ for polishing"""
    source = Path(idea['file'])
    dest_dir = Path("score")
    dest_dir.mkdir(exist_ok=True)

    # Check if score/ already has an idea
    existing = find_current_scoring()
    if existing:
        print(f"⚠️  Already scoring: {existing['name']}")
        print(f"   Complete current idea first (option 2)")
        return None

    dest_file = dest_dir / source.name
    shutil.copy2(source, dest_file)

    return dest_file


def move_to_completed():
    """Move currently scored idea from score/ to completed/"""
    score_path = Path("score")
    completed_path = Path("completed")
    completed_path.mkdir(exist_ok=True)

    # Find current file in score/
    current = find_current_scoring()
    if not current:
        print("❌ No idea in score/ to move")
        return False

    source = Path(current['file'])
    dest = completed_path / source.name

    shutil.move(str(source), str(dest))
    print(f"✅ Moved '{current['name']}' to completed/")
    return True


def show_status():
    """Show current status"""
    print("=" * 70)
    print("📊 Curated Idea Scoring Status")
    print("=" * 70)

    # Current
    current = find_current_scoring()
    if current:
        print(f"\n📝 Currently Scoring:")
        print(f"   {current['name']}")
        print(f"   {current['file']}")
    else:
        print(f"\n📝 Currently Scoring: (none)")

    # Completed
    completed = find_completed_ideas()
    print(f"\n✅ Completed & Polished: {len(completed)}")
    if completed:
        for idea in completed[:5]:
            print(f"   • {idea['name']}")
        if len(completed) > 5:
            print(f"   ... and {len(completed) - 5} more")

    # Available
    all_ideas = find_all_ideas_in_store()
    completed_names = {c['name'] for c in completed}
    available = [i for i in all_ideas if i['name'] not in completed_names and (not current or i['name'] != current['name'])]

    print(f"\n📦 Available in Store: {len(available)}")

    # By category
    categories = {}
    for idea in available:
        cat = idea['category']
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(idea)

    print(f"\n📁 By Category:")
    for cat in sorted(categories.keys()):
        print(f"   {cat}: {len(categories[cat])} ideas")


def interactive_mode():
    """Interactive mode"""
    show_status()

    print(f"\n" + "=" * 70)
    print("📋 Actions")
    print("=" * 70)

    current = find_current_scoring()

    print(f"\n1) Pick idea from store (browse by category)")
    print(f"2) Search for idea (by name/keyword)")
    print(f"3) Create brand new idea")
    print(f"4) Mark current as complete (move to completed/)")
    print(f"5) Discard current (move back to store/)")
    print(f"6) List completed ideas")
    print(f"7) Export completed ideas to JSON")
    print(f"q) Quit")

    choice = input("\nChoice: ").strip().lower()

    if choice == 'q':
        return

    elif choice == '1':
        pick_new_idea()

    elif choice == '2':
        search_ideas()

    elif choice == '3':
        create_new_idea()

    elif choice == '4':
        if not current:
            print("❌ No idea currently being scored")
        else:
            move_to_completed()
            print("\n✅ Idea completed!")
            print(f"\nNext steps:")
            print(f"   • Pick another idea (./next_idea.py)")
            print(f"   • Or export when ready (./export_to_json.py)")

    elif choice == '5':
        if not current:
            print("❌ No idea currently being scored")
        else:
            # Move back to store
            source = Path(current['file'])
            dest = Path("store") / source.relative_to("score")
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(source), str(dest))
            print(f"↩️  Moved back to store: {current['name']}")

    elif choice == '6':
        list_completed()

    elif choice == '7':
        import subprocess
        print("\n🔄 Running export_to_json.py...")
        subprocess.run(['python3', 'export_to_json.py'])

    else:
        print("❌ Invalid choice")


def search_ideas():
    """Search for ideas by name or keyword"""
    all_ideas = find_all_ideas_in_store()
    completed = find_completed_ideas()
    completed_names = {c['name'] for c in completed}
    current = find_current_scoring()

    # Filter available
    available = [i for i in all_ideas if i['name'] not in completed_names and (not current or i['name'] != current['name'])]

    if not available:
        print("\n🎉 No more ideas available in store!")
        return

    print(f"\n🔍 Search Ideas")
    print(f"   Total available: {len(available)}")

    search_query = input("\nSearch (name/keyword): ").strip().lower()

    if not search_query:
        print("❌ Empty search query")
        return

    # Search in name and file path
    matches = []
    for idea in available:
        name_lower = idea['name'].lower()
        category_lower = idea['category'].lower()

        if search_query in name_lower or search_query in category_lower:
            matches.append(idea)

    if not matches:
        print(f"\n❌ No ideas found matching '{search_query}'")
        print(f"\nTry:")
        print(f"   • Broader keywords (e.g., 'agent', 'health', 'data')")
        print(f"   • Category names (e.g., 'infrastructure', 'fintech')")
        return

    print(f"\n✅ Found {len(matches)} idea(s):")
    for i, idea in enumerate(matches, 1):
        print(f"   {i:2d}. [{idea['category']}] {idea['name']}")

    if len(matches) == 1:
        choice = '1'
    else:
        choice = input(f"\nSelect idea # (1-{len(matches)}): ").strip()

    try:
        idx = int(choice) - 1
        selected_idea = matches[idx]
    except (ValueError, IndexError):
        print("❌ Invalid selection")
        return

    # Copy to score/
    dest = copy_idea_to_score(selected_idea)
    if dest:
        print(f"\n✅ Ready to score!")
        print(f"   📝 {selected_idea['name']}")
        print(f"   📁 {dest}")
        print(f"\n📋 Next steps:")
        print(f"   1. Open in Obsidian: {dest}")
        print(f"   2. Open QUICK_REFERENCE.md in side pane")
        print(f"   3. Score all 13 criteria + polish description")
        print(f"   4. Run: ./next_idea.py (mark complete)")


def create_new_idea():
    """Create a brand new idea from scratch"""
    current = find_current_scoring()
    if current:
        print(f"\n⚠️  Already scoring: {current['name']}")
        print(f"   Complete current idea first (option 4)")
        return

    print(f"\n✨ Create New Business Idea")
    print(f"=" * 70)

    # Get idea details
    idea_name = input("\nIdea Name: ").strip()
    if not idea_name:
        print("❌ Name required")
        return

    # Category
    print(f"\n📁 Choose category:")
    categories = [
        "Agent Infrastructure",
        "Healthcare",
        "FinTech",
        "DevOps",
        "Data-Analytics",
        "Transcription",
        "Video-Transcription",
        "Document Processing",
        "Legal",
        "Agriculture-IoT",
        "Internal Tools",
        "Other"
    ]

    for i, cat in enumerate(categories, 1):
        print(f"   {i:2d}. {cat}")

    cat_choice = input(f"\nCategory # (1-{len(categories)}) or type new: ").strip()

    try:
        cat_idx = int(cat_choice) - 1
        category = categories[cat_idx]
    except (ValueError, IndexError):
        category = cat_choice if cat_choice else "Other"

    # Generate filename
    import time
    timestamp = int(time.time())
    filename = f"new-{timestamp}-{idea_name.lower().replace(' ', '_')[:30]}.md"

    # Load template
    template_path = Path(".templates/business-idea-template-v2.md")
    if template_path.exists():
        with open(template_path, 'r') as f:
            template = f.read()

        # Replace placeholders
        from datetime import datetime
        content = template.replace("{{title}}", idea_name)
        content = content.replace("{{date:YYYY-MM-DD}}", datetime.now().strftime("%Y-%m-%d"))
        content = content.replace("{{date:MMMM DD, YYYY}}", datetime.now().strftime("%B %d, %Y"))

        # Update frontmatter
        content = re.sub(r'^id:.*$', f'id: {timestamp}', content, flags=re.MULTILINE)
        content = re.sub(r'^name:.*$', f'name: {idea_name}', content, flags=re.MULTILINE)
        content = re.sub(r'^market_segment:.*$', f'market_segment: {category}', content, flags=re.MULTILINE)
    else:
        # Fallback minimal template
        content = f"""---
id: {timestamp}
name: {idea_name}
market_segment: {category}
status: to-score
created: {datetime.now().strftime("%Y-%m-%d")}
criteria_version: 1763834461
---

# {idea_name}

**Created:** {datetime.now().strftime("%B %d, %Y")}

**Market Segment:** [[{category}]]
**ID:** {timestamp}

## 💡 Detailed Description

**What It Is:**


**How It Works:**


**Why It Matters:**


**Market Opportunity:**


## 🎯 Decision Criteria (v2 - Fail Fast Strategy)

Use QUICK_REFERENCE.md for scoring guide.

### Speed Criteria

#### Time_To_Market (25%)
- **Score:** /10
- **Estimate:** ___ months
- **Notes:**

#### Technical_Feasibility (10%)
- **Score:** /10
- **Notes:**

#### Resource_Requirements (10%)
- **Score:** /10
- **Estimate:** $___
- **Notes:**

### Revenue Criteria

#### Revenue_Potential (12%)
- **Score:** /10
- **Year 1 Target:** $___
- **Notes:**

#### Customer_Acquisition_Cost (8%)
- **Score:** /10
- **Estimated CAC:** $___
- **Notes:**

#### Market_Readiness (5%)
- **Score:** /10
- **Notes:**

### Defensibility Criteria

#### Competition_Level (7%)
- **Score:** /10
- **Notes:**

#### Differentiation (6%)
- **Score:** /10
- **Notes:**

#### Strategic_Fit (7%)
- **Score:** /10
- **Notes:**

### Execution Criteria

#### Team_Expertise (5%)
- **Score:** /10
- **Notes:**

#### Regulatory_Compliance (3%)
- **Score:** /10
- **Notes:**

#### Exit_Potential (2%)
- **Score:** /10
- **Notes:**

### Nice-to-Have

#### Scalability (5%)
- **Score:** /10
- **Notes:**
"""

    # Create in score/ directory
    score_path = Path("score")
    score_path.mkdir(exist_ok=True)
    dest_file = score_path / filename

    with open(dest_file, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"\n✅ Created new idea!")
    print(f"   📝 {idea_name}")
    print(f"   📁 {dest_file}")
    print(f"   📂 Category: {category}")
    print(f"\n📋 Next steps:")
    print(f"   1. Open in Obsidian: {dest_file}")
    print(f"   2. Fill in description sections")
    print(f"   3. Score all 13 criteria")
    print(f"   4. Run: ./next_idea.py (mark complete)")
    print(f"\n💡 Tip: Open QUICK_REFERENCE.md in side pane for scoring help")


def pick_new_idea():
    """Pick a new idea from store/"""
    all_ideas = find_all_ideas_in_store()
    completed = find_completed_ideas()
    completed_names = {c['name'] for c in completed}
    current = find_current_scoring()

    # Filter available
    available = [i for i in all_ideas if i['name'] not in completed_names and (not current or i['name'] != current['name'])]

    if not available:
        print("\n🎉 No more ideas available in store!")
        print(f"   Either all scored, or pick from completed/ to revise")
        return

    # Group by category
    categories = {}
    for idea in available:
        cat = idea['category']
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(idea)

    print(f"\n📁 Pick by category:")
    cats = sorted(categories.keys())
    for i, cat in enumerate(cats, 1):
        print(f"   {i:2d}. {cat} ({len(categories[cat])} ideas)")

    cat_choice = input("\nCategory # (or 'a' for all): ").strip().lower()

    if cat_choice == 'a':
        ideas_to_show = available
    else:
        try:
            cat_idx = int(cat_choice) - 1
            selected_cat = cats[cat_idx]
            ideas_to_show = categories[selected_cat]
        except (ValueError, IndexError):
            print("❌ Invalid category")
            return

    # Show ideas
    print(f"\n💡 Ideas:")
    for i, idea in enumerate(ideas_to_show, 1):
        print(f"   {i:2d}. [{idea['category']}] {idea['name']}")

    idea_choice = input(f"\nIdea # (1-{len(ideas_to_show)}): ").strip()

    try:
        idea_idx = int(idea_choice) - 1
        selected_idea = ideas_to_show[idea_idx]
    except (ValueError, IndexError):
        print("❌ Invalid idea number")
        return

    # Copy to score/
    dest = copy_idea_to_score(selected_idea)
    if dest:
        print(f"\n✅ Ready to score!")
        print(f"   📝 {selected_idea['name']}")
        print(f"   📁 {dest}")
        print(f"\n📋 Next steps:")
        print(f"   1. Open in Obsidian: {dest}")
        print(f"   2. Open QUICK_REFERENCE.md in side pane")
        print(f"   3. Score all 13 criteria + polish description")
        print(f"   4. Run: ./next_idea.py (mark complete)")


def list_completed():
    """List all completed ideas"""
    completed = find_completed_ideas()

    if not completed:
        print("\n📦 No completed ideas yet")
        print("   Score some ideas first!")
        return

    print(f"\n✅ Completed Ideas ({len(completed)}):")
    for i, idea in enumerate(completed, 1):
        print(f"   {i:2d}. {idea['name']}")

    print(f"\n💡 When ready, run:")
    print(f"   ./export_to_json.py")
    print(f"   (Exports {len(completed)} ideas for TOPSIS comparison)")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == 'status':
            show_status()
        elif cmd == 'complete':
            move_to_completed()
        elif cmd == 'list':
            list_completed()
        else:
            print(f"Usage: {sys.argv[0]} [status|complete|list]")
    else:
        interactive_mode()
