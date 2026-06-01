# RepoLens AI

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-red)
![AI](https://img.shields.io/badge/AI-Powered-purple)
![License](https://img.shields.io/badge/License-MIT-green)

AI-powered GitHub repository auditor that analyzes any public repository and generates a quality report, tech stack detection, improvement roadmap, and suggested GitHub issues.

## Features

- 🔍 **GitHub Repository Analysis** — Paste any public repo URL
- 📊 **README Quality Scoring** — Automated checklist (8 criteria)
- 🛠 **Tech Stack Detection** — Auto-detect languages and frameworks
- 📁 **Project Structure Score** — Scoring based on best practices
- 🤖 **AI Maintainer Report** — LLM-powered analysis and recommendations
- 📋 **Suggested GitHub Issues** — Auto-generated improvement tasks
- 🗺 **7-Day Roadmap** — Actionable improvement plan
- 📥 **Markdown Export** — Download full report

## Tech Stack

- **Python 3.10+**
- **Streamlit** — Interactive web UI
- **OpenAI API** — AI analysis engine
- **Requests + BeautifulSoup** — GitHub data fetching
- **Pydantic** — Data validation

## Installation

```bash
git clone https://github.com/yourusername/repolens-ai.git
cd repolens-ai
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Environment Variables

Create `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

## Usage

```bash
streamlit run app.py
```

Open `http://localhost:8501` and paste a GitHub repository URL.

## Example Use Cases

- Audit your own GitHub project before sharing
- Improve README quality for open-source repos
- Generate issue ideas for project improvement
- Prepare projects for portfolio presentation
- Review open-source repositories for contribution

## How It Works

1. **Fetch** — Downloads key files from the repository (README, configs, CI workflows)
2. **Analyze** — Detects tech stack, scores README quality, evaluates project structure
3. **AI Report** — Generates detailed analysis using LLM (strengths, weaknesses, roadmap)
4. **Export** — Download complete report as Markdown

## Project Structure

```
repolens-ai/
├── app.py                  # Streamlit application
├── requirements.txt        # Python dependencies
├── .env.example            # Environment template
├── src/
│   ├── github_fetcher.py   # GitHub file fetcher
│   ├── analyzer.py         # Tech stack & README analyzer
│   ├── scoring.py          # Project scoring engine
│   ├── ai_engine.py        # OpenAI integration
│   └── report_builder.py   # Markdown report generator
├── examples/
│   └── sample_report.md    # Example output
├── docs/
│   ├── architecture.md     # System architecture
│   └── workflow.md         # Workflow documentation
└── LICENSE                 # MIT License
```

## Roadmap

- [ ] GitHub API integration (stars, forks, issues count)
- [ ] Issue auto-creation via GitHub API
- [ ] Pull request review integration
- [ ] Docker deployment support
- [ ] Multi-repo comparison dashboard
- [ ] Local LLM support (Ollama)
- [ ] CI/CD pipeline analysis
- [ ] Security vulnerability scanning

## License

MIT
