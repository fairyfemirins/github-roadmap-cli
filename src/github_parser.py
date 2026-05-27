"""
Fetch GitHub roadmap data (Projects, Milestones, Issues) via GitHub API.
Supports public repos only (no auth).
"""
import requests
from datetime import datetime
from typing import List, Dict, Optional


def fetch_github_projects(owner: str, repo: str) -> List[Dict]:
    """Fetch GitHub Projects for a repo."""
    url = f"https://api.github.com/repos/{owner}/{repo}/projects"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()


def fetch_milestones(owner: str, repo: str) -> List[Dict]:
    """Fetch GitHub Milestones for a repo."""
    url = f"https://api.github.com/repos/{owner}/{repo}/milestones"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()


def fetch_issues(owner: str, repo: str, milestone: Optional[str] = None) -> List[Dict]:
    """Fetch GitHub Issues (optionally filtered by milestone)."""
    url = f"https://api.github.com/repos/{owner}/{repo}/issues"
    params = {"milestone": milestone} if milestone else {}
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()


def parse_timeline_data(owner: str, repo: str) -> List[Dict]:
    """Aggregate data into a timeline-friendly format."""
    milestones = fetch_milestones(owner, repo)
    issues = fetch_issues(owner, repo)
    
    timeline_data = []
    for milestone in milestones:
        timeline_data.append({
            "title": milestone["title"],
            "start_date": milestone["due_on"],
            "end_date": milestone["due_on"],
            "type": "milestone",
            "description": milestone["description"],
        })
    
    for issue in issues:
        if "pull_request" not in issue:  # Skip PRs
            timeline_data.append({
                "title": issue["title"],
                "start_date": issue["created_at"],
                "end_date": issue["closed_at"] if issue["closed_at"] else None,
                "type": "issue",
                "status": issue["state"],
                "description": issue["body"],
            })
    
    return timeline_data