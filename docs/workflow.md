# Workflow

## Step-by-Step Process

### 1. User Input
User pastes a GitHub repository URL:
```
https://github.com/fastapi/fastapi
```

### 2. URL Parsing
Extract owner and repo name:
- owner: `fastapi`
- repo: `fastapi`

### 3. File Fetching
Download key files from GitHub raw URLs:
- README.md
- requirements.txt / package.json / pyproject.toml
- Dockerfile
- LICENSE
- .env.example
- CI workflow files

Fallback branches: main → master → dev

### 4. Tech Stack Detection
Analyze file contents to detect:
- Python (requirements.txt, pyproject.toml)
- Node.js (package.json)
- React/Vue/Next.js (package.json contents)
- Docker (Dockerfile)
- GitHub Actions (.github/workflows/*)
- Go, Rust, PHP, Java (respective config files)

### 5. README Quality Analysis
Check for 8 criteria:
- ✅ Title (# heading)
- ✅ Description (>300 chars)
- ✅ Installation instructions
- ✅ Usage guide
- ✅ Features list
- ✅ Environment variables
- ✅ License mention
- ✅ Contributing guide

Score = (passed checks / 8) × 100

### 6. Project Structure Score
Points for best-practice files:
- README.md: 20 pts
- LICENSE: 10 pts
- Config files: 10 pts each
- CI workflows: 15 pts each
- .env.example: 10 pts

### 7. AI Analysis
Send context to OpenAI API:
- Repository name and detected stack
- README and project scores
- README content (truncated to 6000 chars)

Generate:
- Project summary
- Strengths and weaknesses
- Missing production files
- Suggested GitHub issues
- 7-day improvement roadmap
- Portfolio readiness score

### 8. Report Generation
Combine static analysis + AI report into downloadable Markdown.
