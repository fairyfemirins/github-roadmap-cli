"""
Generate a static HTML/JS timeline from GitHub data using vis-timeline.
"""
import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict


def generate_timeline_html(data: List[Dict], output_path: str) -> None:
    """Generate HTML/JS timeline from data."""
    template_path = Path(__file__).parent.parent / "templates" / "timeline.html"
    with open(template_path, "r") as f:
        template = f.read()
    
    # Convert data to vis-timeline format
    items = []
    for item in data:
        start = datetime.strptime(item["start_date"], "%Y-%m-%dT%H:%M:%SZ") if item["start_date"] else None
        end = datetime.strptime(item["end_date"], "%Y-%m-%dT%H:%M:%SZ") if item["end_date"] else None
        
        items.append({
            "id": len(items) + 1,
            "content": item["title"],
            "start": start.isoformat() if start else None,
            "end": end.isoformat() if end else None,
            "group": item["type"],
            "className": f"status-{item.get('status', 'open')}",
        })
    
    # Inject data into template
    html = template.replace("// DATA_PLACEHOLDER", f"const items = new vis.DataSet({json.dumps(items)});")
    
    with open(output_path, "w") as f:
        f.write(html)