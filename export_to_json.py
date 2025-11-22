#!/usr/bin/env python3
"""
Export business ideas from Obsidian markdown to TOPSIS JSON format

Extracts scores from markdown frontmatter/body and generates JSON for crewai-decision agent.
Uses new 13-criteria schema (v2).
"""

import os
import json
import re
from pathlib import Path
from datetime import datetime
import yaml


# New 13 criteria (v2)
CRITERIA = [
    "Time_To_Market",
    "Technical_Feasibility",
    "Resource_Requirements",
    "Revenue_Potential",
    "Customer_Acquisition_Cost",
    "Market_Readiness",
    "Competition_Level",
    "Differentiation",
    "Strategic_Fit",
    "Team_Expertise",
    "Regulatory_Compliance",
    "Exit_Potential",
    "Scalability"
]

# Beneficial criteria (higher is better)
BENEFICIAL = [
    "Technical_Feasibility",
    "Revenue_Potential",
    "Market_Readiness",
    "Differentiation",
    "Strategic_Fit",
    "Team_Expertise",
    "Exit_Potential",
    "Scalability"
]

# Cost criteria (lower is better - inverted)
COST = [
    "Time_To_Market",
    "Resource_Requirements",
    "Customer_Acquisition_Cost",
    "Competition_Level",
    "Regulatory_Compliance"
]


def extract_frontmatter(content: str):
    """Extract YAML frontmatter from markdown"""
    match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
    if match:
        try:
            return yaml.safe_load(match.group(1))
        except yaml.YAMLError:
            return {}
    return {}


def extract_scores_from_markdown(content: str):
    """
    Extract criterion scores from markdown body

    Looks for patterns like:
    - **Score:** 8/10
    - Score: 7
    - **Score:** 9
    """
    scores = {}

    # Match patterns like "**Score:** 8/10" or "Score: 7"
    score_pattern = r'\*\*Score:\*\*\s*(\d+)(?:/10)?'

    # Split content into sections by criterion headers
    for criterion in CRITERIA:
        # Look for criterion header followed by score
        section_pattern = rf'#{1,4}\s+{criterion}.*?\n.*?\*\*Score:\*\*\s*(\d+)(?:/10)?'
        match = re.search(section_pattern, content, re.IGNORECASE | re.DOTALL)

        if match:
            score = int(match.group(1))
            scores[criterion] = score

    return scores


def find_all_idea_files(base_path: str = "completed"):
    """
    Find all markdown files that contain business ideas

    By default, only scans completed/ directory (curated, scored ideas)
    """
    idea_files = []

    search_path = Path(base_path)
    if not search_path.exists():
        print(f"⚠️  Directory '{base_path}' doesn't exist yet.")
        print(f"   Score some ideas first with ./next_idea.py")
        return []

    # Skip these directories
    skip_dirs = {'.git', '.obsidian', '.trash', 'assets', '.templates', 'node_modules'}

    for root, dirs, files in os.walk(search_path):
        # Remove skip directories from search
        dirs[:] = [d for d in dirs if d not in skip_dirs]

        for file in files:
            if file.endswith('.md') and not file.startswith('.'):
                filepath = Path(root) / file

                # Skip certain files
                if file in ['README.md', 'SCORING_GUIDE.md', 'CRITERIA.md',
                           'OVERVIEW_REPORT.md', 'VISUALIZATIONS.md', 'WORKFLOW.md',
                           'QUICK_REFERENCE.md']:
                    continue

                # Check if it's an idea file (has frontmatter with id or name)
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                    fm = extract_frontmatter(content)

                    if fm.get('id') or fm.get('name'):
                        idea_files.append(filepath)

    return sorted(idea_files)


def extract_idea_data(filepath: Path):
    """Extract idea name and scores from markdown file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    frontmatter = extract_frontmatter(content)
    scores = extract_scores_from_markdown(content)

    # Get idea name from frontmatter or filename
    idea_name = frontmatter.get('name')
    if not idea_name:
        # Try to extract from first # header
        header_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
        if header_match:
            idea_name = header_match.group(1).strip()
        else:
            # Fallback to filename
            idea_name = filepath.stem.replace('-', ' ').replace('_', ' ').title()

    return {
        'name': idea_name,
        'scores': scores,
        'frontmatter': frontmatter,
        'filepath': str(filepath)
    }


def validate_scores(idea_data: dict):
    """Check if idea has all required scores"""
    missing = []
    invalid = []

    for criterion in CRITERIA:
        if criterion not in idea_data['scores']:
            missing.append(criterion)
        else:
            score = idea_data['scores'][criterion]
            if not (1 <= score <= 10):
                invalid.append(f"{criterion}={score}")

    return missing, invalid


def export_to_json(output_file: str = "rrecktek_business_ideas_v2.json"):
    """Main export function"""
    print("🔍 Scanning for business idea markdown files...")
    idea_files = find_all_idea_files()
    print(f"   Found {len(idea_files)} potential idea files")

    ideas_data = []
    skipped = []
    incomplete = []

    for filepath in idea_files:
        try:
            idea_data = extract_idea_data(filepath)
            missing, invalid = validate_scores(idea_data)

            if missing:
                incomplete.append({
                    'name': idea_data['name'],
                    'file': str(filepath),
                    'missing': missing,
                    'invalid': invalid
                })
                print(f"   ⚠️  {idea_data['name']}: Missing {len(missing)} criteria")
                continue

            if invalid:
                incomplete.append({
                    'name': idea_data['name'],
                    'file': str(filepath),
                    'missing': missing,
                    'invalid': invalid
                })
                print(f"   ⚠️  {idea_data['name']}: Invalid scores: {', '.join(invalid)}")
                continue

            ideas_data.append(idea_data)
            print(f"   ✅ {idea_data['name']}")

        except Exception as e:
            skipped.append({'file': str(filepath), 'error': str(e)})
            print(f"   ❌ {filepath.name}: {e}")

    print(f"\n📊 Summary:")
    print(f"   ✅ Complete: {len(ideas_data)}")
    print(f"   ⚠️  Incomplete: {len(incomplete)}")
    print(f"   ❌ Errors: {len(skipped)}")

    if not ideas_data:
        print("\n❌ No complete ideas found. Please score your ideas first.")
        return

    # Build TOPSIS JSON format
    topsis_json = {
        "ideas": [idea['name'] for idea in ideas_data],
        "criteria": CRITERIA,
        "beneficial_criteria": BENEFICIAL,
        "cost_criteria": COST,
        "scores": []
    }

    # Build score matrix
    for idea in ideas_data:
        row = [idea['scores'][criterion] for criterion in CRITERIA]
        topsis_json["scores"].append(row)

    # Add metadata
    topsis_json["metadata"] = {
        "generated": datetime.now().isoformat(),
        "num_ideas": len(ideas_data),
        "num_criteria": len(CRITERIA),
        "criteria_version": "1763834461",
        "source": "Obsidian markdown export"
    }

    # Write to file
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(topsis_json, f, indent=2)

    print(f"\n✅ Exported to: {output_file}")
    print(f"\n📋 Next steps:")
    print(f"   1. Copy to agent: cp {output_file} /path/to/crewai-decision/input/")
    print(f"   2. Run analysis:")
    print(f"      curl -X POST http://192.168.1.134:8085/job \\")
    print(f"        -H 'Content-Type: application/json' \\")
    print(f"        -d '{{\"input_file\": \"{output_file}\", \"preset\": \"fail_fast\"}}'")

    # Write incomplete ideas report
    if incomplete:
        report_file = "incomplete_ideas_report.json"
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump({
                'incomplete_ideas': incomplete,
                'total': len(incomplete),
                'timestamp': datetime.now().isoformat()
            }, f, indent=2)

        print(f"\n⚠️  Incomplete ideas report: {report_file}")
        print(f"   {len(incomplete)} ideas need scoring. Check the report for details.")


if __name__ == "__main__":
    export_to_json()
