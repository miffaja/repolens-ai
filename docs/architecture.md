# Architecture

## System Overview

```
User (Browser)
    │
    ▼
┌─────────────────┐
│   Streamlit UI  │  ← app.py
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ GitHub Fetcher  │  ← src/github_fetcher.py
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    Analyzer     │  ← src/analyzer.py
├─────────────────┤
│    Scoring      │  ← src/scoring.py
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   AI Engine     │  ← src/ai_engine.py (OpenAI API)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Report Builder  │  ← src/report_builder.py
└─────────────────┘
```

## Components

### GitHub Fetcher
- Parses GitHub URLs
- Fetches raw files from multiple branches (main, master, dev)
- Handles common project files (README, configs, CI workflows)

### Analyzer
- Detects tech stack from file contents
- Analyzes README quality (8 criteria checklist)
- Returns structured analysis data

### Scoring Engine
- Calculates project seriousness score
- Based on presence of best-practice files
- Scoring rules: README (20), LICENSE (10), configs (10-15 each)

### AI Engine
- Sends context to OpenAI API
- Generates detailed maintainer report
- Returns strengths, weaknesses, roadmap, suggested issues

### Report Builder
- Combines static analysis + AI report
- Generates downloadable Markdown report
