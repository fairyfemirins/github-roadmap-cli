"""
CLI for GitHub Roadmap Timeline Generator.
"""
import argparse
from src.github_parser import parse_timeline_data
from src.timeline_generator import generate_timeline_html


def main():
    parser = argparse.ArgumentParser(description="Generate a timeline from GitHub roadmap data.")
    parser.add_argument("--owner", required=True, help="GitHub repository owner")
    parser.add_argument("--repo", required=True, help="GitHub repository name")
    parser.add_argument("--output", default="timeline.html", help="Output HTML file path")
    args = parser.parse_args()
    
    data = parse_timeline_data(args.owner, args.repo)
    generate_timeline_html(data, args.output)
    print(f"Timeline generated: {args.output}")


if __name__ == "__main__":
    main()