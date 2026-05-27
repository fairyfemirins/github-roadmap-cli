# GitHub Roadmap Timeline Generator

Generate a **static HTML/JS timeline** from GitHub roadmap data (Milestones, Issues). Share progress with non-technical stakeholders without requiring GitHub access.

![Timeline Example](https://i.imgur.com/XYZ1234.png)

## Features
- Fetch GitHub Milestones and Issues (public repos only).
- Generate a **static HTML/JS timeline** (no server required).
- Customizable styling (CSS).
- Lightweight (~100KB).

## Installation
```bash
pip install requests
```

## Usage
```bash
python -m src.cli --owner torvalds --repo linux --output timeline.html
```

## Output
- `timeline.html`: Open in any browser.

## Example
```bash
python -m src.cli --owner vuejs --repo vue --output vue_roadmap.html
```

## License
MIT