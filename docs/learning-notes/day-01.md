# Day 1 — AI Engineering Bootcamp

## 1. Development Environment

Tools installed and configured:

- Python 3.14.7
- pip 26.2.1
- Git 2.55.0
- VS Code 1.146.0

## 2. Python Virtual Environment

A virtual environment provides an isolated environment for a Python project.

Command used:

```powershell
python -m venv .venv
```

Activation in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

## 3. Python Dependencies

Installed packages:

- openai
- python-dotenv
- requests

Installed using:

```powershell
python -m pip install openai python-dotenv requests
```

Saved dependencies using:

```powershell
python -m pip freeze > requirements.txt
```

## 4. Environment Variables

Created a `.env` file to store configuration values and API credentials.

Used `python-dotenv` to load environment variables and Python's `os.getenv()` to retrieve them.

## 5. Git and GitHub

Learned:

- `git init` — initialize a repository.
- `git add` — stage changes.
- `git commit` — save a project snapshot.
- `git push` — upload commits to GitHub.
- `git pull` — retrieve remote changes.
- `git status` — inspect repository status.

Created a GitHub repository and successfully pushed the initial project commit.

## 6. Project Organization

Created folders for:

- AI applications
- Documentation
- Daily learning notes

Created `.gitignore` to exclude `.env`, `.venv`, and unnecessary Python files.

## 7. Key Lessons

- A virtual environment isolates project dependencies.
- `requirements.txt` records project dependencies.
- `.env` stores environment configuration.
- `.gitignore` prevents selected files from being tracked.
- Git tracks project history through commits.
- GitHub hosts remote Git repositories.

## 8. Day 1 Outcome

Successfully configured the local Python development environment, organized the bootcamp project, and connected the project to GitHub.

GitHub repository: https://github.com/Randy433/ai-engineering-bootcamp
