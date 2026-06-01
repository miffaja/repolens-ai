import requests

COMMON_FILES = [
    "README.md", "requirements.txt", "package.json", "pyproject.toml",
    "Dockerfile", "LICENSE", ".env.example", "go.mod", "Cargo.toml",
    "composer.json", "pom.xml", ".github/workflows/ci.yml", ".github/workflows/main.yml",
]

def parse_github_url(repo_url: str):
    clean = repo_url.strip().replace("https://github.com/", "").rstrip("/")
    parts = clean.split("/")
    if len(parts) < 2:
        raise ValueError("Invalid GitHub URL")
    return parts[0], parts[1].replace(".git", "")

def fetch_raw_file(owner, repo, branch, path):
    try:
        r = requests.get(f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{path}", timeout=10)
        return r.text if r.status_code == 200 else None
    except:
        return None

def fetch_repo_files(repo_url: str):
    owner, repo = parse_github_url(repo_url)
    found = {}
    for f in COMMON_FILES:
        for branch in ["main", "master", "dev"]:
            content = fetch_raw_file(owner, repo, branch, f)
            if content:
                found[f] = content
                break
    return {"owner": owner, "repo": repo, "files": found}
