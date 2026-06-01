import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def build_prompt(repo_name, files, stack, readme_score, project_score):
    readme = files.get("README.md", "")[:6000]
    return f"""You are a senior software engineer and open-source maintainer.
Analyze this GitHub repository: {repo_name}

Stack: {stack}
README Score: {readme_score}/100
Project Score: {project_score}/100

README:
{readme}

Return markdown with:
# Repository Summary
# What This Project Does
# Detected Tech Stack
# Strengths
# Weaknesses
# Missing Files
# Suggested GitHub Issues
# 7-Day Improvement Roadmap
# Final Portfolio Score"""

def generate_ai_report(repo_name, files, stack, readme_score, project_score):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "⚠️ OPENAI_API_KEY missing. Add to .env file."
    client = OpenAI(api_key=api_key)
    prompt = build_prompt(repo_name, files, stack, readme_score, project_score)
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a strict but helpful senior software engineer."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.3,
    )
    return resp.choices[0].message.content
