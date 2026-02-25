"""
Telecom Research Digest Generator (Final Engineering Version)
Includes missing-key protection and execution observability.
"""
import json
from pathlib import Path
from datetime import datetime

# Path Configuration
INPUT_FILE = Path("data/results.json")
REPORT_FILE = Path("Research_Digest.md")

def create_markdown_report():
    """Generates a professional research report from JSON data."""
    if not INPUT_FILE.exists():
        print(f"[ERROR] Knowledge base missing: {INPUT_FILE.resolve()}")
        return

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"[ERROR] Failed to parse JSON: {e}")
        return

    # 1. Building the Report Content (The Intel Layer)
    report = f"# 🛰️ Telecom Research Weekly Digest\n"
    report += f"*Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n\n"
    report += "---\n\n"
    report += "## 📈 Executive Summary\n"
    report += f"Total papers analyzed this week: **{len(data)}**\n\n"
    
    report += "## 📂 Research by Category\n"
    topics = set(item.get('topic', 'Unclassified') for item in data)
    for topic in topics:
        report += f"### 🔹 {topic}\n"
        papers_in_topic = [p for p in data if p.get('topic', 'Unclassified') == topic]
        for p in papers_in_topic:
            report += f"#### **{p.get('title', 'Unknown Title')}**\n"
            report += f"- **Keywords:** `{', '.join(p.get('keywords', []))}`\n"
            report += f"- **Key Finding:** *{p.get('summary', 'Summary not available.')}*\n"
            report += f"- **Source:** `{p.get('file', 'N/A')}`\n\n"

    report += "---\n*UCL MSc Telecommunications - Automated Intel Pipeline v1.2*\n"

    # 2. Writing to File (This must be INSIDE the function)
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write(report)
    
    # 3. Observability Metrics (What the Professor wants to see)
    file_size = len(report)
    print(f"\n[SUCCESS] Stakeholder report generated: {REPORT_FILE.resolve()}")
    print(f"[INFO] Report size: {file_size} characters written.")

if __name__ == "__main__":
    create_markdown_report()