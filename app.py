import streamlit as st
from src.github_fetcher import fetch_repo_files
from src.analyzer import detect_stack, analyze_readme
from src.scoring import calculate_project_score
from src.ai_engine import generate_ai_report
from src.report_builder import build_static_report

st.set_page_config(page_title="RepoLens AI", page_icon="🧠", layout="wide")

st.title("🧠 RepoLens AI")
st.caption("AI-powered GitHub repository auditor for developers, founders, and open-source maintainers.")

repo_url = st.text_input("Paste GitHub repository URL", placeholder="https://github.com/username/repository")

if st.button("Analyze Repository") and repo_url:
    with st.spinner("Fetching repository files..."):
        repo_data = fetch_repo_files(repo_url)
    
    files = repo_data["files"]
    if not files:
        st.error("No supported files found. Make sure the repository is public.")
        st.stop()
    
    stack = detect_stack(files)
    readme_content = files.get("README.md", "")
    readme_analysis = analyze_readme(readme_content) if readme_content else {"score": 0, "checks": {}}
    project_score = calculate_project_score(files)
    
    c1, c2, c3 = st.columns(3)
    c1.metric("Files Detected", len(files))
    c2.metric("README Score", f"{readme_analysis['score']}/100")
    c3.metric("Project Score", f"{project_score['score']}/100")
    
    st.subheader("Detected Tech Stack")
    st.write(stack)
    
    st.subheader("Static Analysis Report")
    st.markdown(build_static_report(repo_data, stack, readme_analysis, project_score))
    
    st.subheader("AI Maintainer Report")
    with st.spinner("Generating AI report..."):
        ai_report = generate_ai_report(
            f"{repo_data['owner']}/{repo_data['repo']}", files, stack,
            readme_analysis["score"], project_score["score"]
        )
    st.markdown(ai_report)
    
    st.download_button("Download Markdown Report",
        build_static_report(repo_data, stack, readme_analysis, project_score) + "\n\n" + ai_report,
        "repolens_report.md", "text/markdown")
