def build_static_report(repo_data, stack, readme_analysis, project_score):
    owner, repo = repo_data["owner"], repo_data["repo"]
    files = repo_data["files"]
    
    report = f"""# RepoLens AI Report

## Repository
{owner}/{repo}

## Files Detected
{chr(10).join(f'- {f}' for f in files.keys())}

## Detected Tech Stack
{chr(10).join(f'- {t}' for t in stack)}

## README Quality Score
{readme_analysis['score']}/100

## README Checklist
"""
    for item, ok in readme_analysis["checks"].items():
        report += f"- {'✅' if ok else '❌'} {item}\n"
    
    report += f"""
## Project Seriousness Score
{project_score['score']}/100

## Project Structure Breakdown
"""
    for name, data in project_score["breakdown"].items():
        report += f"- {'✅' if data['exists'] else '❌'} {name}: {data['points']} pts\n"
    return report
