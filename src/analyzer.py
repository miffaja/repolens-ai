def detect_stack(files: dict):
    stack = []
    if "requirements.txt" in files or "pyproject.toml" in files:
        stack.append("Python")
    if "package.json" in files:
        stack.append("Node.js / JavaScript")
        pkg = files.get("package.json", "").lower()
        for tech in ["react", "next", "vue", "angular", "express"]:
            if tech in pkg:
                stack.append(tech.capitalize())
    if "Dockerfile" in files: stack.append("Docker")
    if any(w in files for w in [".github/workflows/ci.yml", ".github/workflows/main.yml"]): stack.append("GitHub Actions")
    if "go.mod" in files: stack.append("Go")
    if "Cargo.toml" in files: stack.append("Rust")
    if "composer.json" in files: stack.append("PHP")
    if "pom.xml" in files: stack.append("Java")
    return list(set(stack))

def analyze_readme(readme: str):
    checks = {
        "title": "#" in readme,
        "description": len(readme) > 300,
        "installation": "install" in readme.lower(),
        "usage": "usage" in readme.lower() or "how to use" in readme.lower(),
        "features": "feature" in readme.lower(),
        "env": ".env" in readme.lower() or "environment" in readme.lower(),
        "license": "license" in readme.lower(),
        "contributing": "contributing" in readme.lower(),
    }
    return {"score": int(sum(checks.values()) / len(checks) * 100), "checks": checks}
