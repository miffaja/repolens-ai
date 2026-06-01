def calculate_project_score(files: dict):
    rules = {
        "README.md": 20, "LICENSE": 10, "requirements.txt": 10, "package.json": 10,
        "pyproject.toml": 10, ".env.example": 10, "Dockerfile": 10,
        ".github/workflows/ci.yml": 15, ".github/workflows/main.yml": 15,
    }
    score = 0
    breakdown = {}
    for name, pts in rules.items():
        exists = name in files
        breakdown[name] = {"exists": exists, "points": pts if exists else 0}
        if exists: score += pts
    return {"score": min(score, 100), "breakdown": breakdown}
