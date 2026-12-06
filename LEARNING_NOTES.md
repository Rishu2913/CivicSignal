# CivicSignal — Learning Notes

## Day 1: Development foundation

Environment: Windows, VS Code, PowerShell, Python 3.12.10, Streamlit 1.68.0, Git and GitHub.

### 001 — Project fundamentals
- Frontend: interface users interact with.
- Backend: logic that processes requests and data.
- Database: persistent organized data storage.
- AI: systems performing tasks associated with intelligence.
- ML: learning patterns from data.
- NLP: computational processing of human language.
- MVP: minimum viable product, a small usable version of a product.
- CivicSignal plans to classify complaints, suggest duplicates, prioritize issues and support administrators. These features are not implemented yet.

**Viva:** Why build an MVP? To validate the core workflow before adding complexity.

### 002 — Development tools
- VS Code: source code editor with development extensions.
- Python: programming language and runtime used for application logic.
- pip: Python package installer.
- Git: version control system.
- GitHub: remote Git repository hosting.

```powershell
python --version
python -m pip --version
git --version
```
**Viva:** Is GitHub required for Git? No; Git works locally.

### 003 — Terminal and commands
- Terminal: interface for interacting with a shell.
- PowerShell: Windows shell and scripting language.
- CLI: command-line interface.
- Interpreter: executes Python code.
- Argument: value or option passed to a command.
- `-m`: executes a Python module as a script using the selected interpreter.

**Viva:** Why use `python -m pip`? It associates pip with the selected Python interpreter.

### 004 — Project workspace
- Root directory: top-level project folder (`D:\PROJECT\CivicSignal`).
- Workspace: folder or folders opened in the editor.
- Path: location of a file or directory.
- Working directory: current directory of a process.
- Integrated terminal: shell accessible inside VS Code.

**Viva:** Why open the project root? Relative paths and project commands are easier to manage consistently.

### 005 — Virtual environments
- Library: reusable code providing functionality.
- Package: distributable or importable collection of Python code (depending on context).
- Dependency: software required by another component.
- Compatibility: ability of software versions to work together.
- `venv`: built-in Python module for isolated environments.
- Global environment: base interpreter and its installed packages.
- Isolation: separating project dependencies from other projects.

**Viva:** Why use a virtual environment? To reduce dependency conflicts between projects.

### 006 — Python versions and installation
- Package manager: tool for installing and updating software.
- WinGet: Windows package manager.
- Python launcher (`py`): selects installed Python versions.
- Default interpreter: Python selected when no version is specified, depending on command and PATH.
- Backward compatibility: newer software supporting older interfaces or behavior.
- Side-by-side installation: multiple Python versions installed together.

```powershell
winget install --id Python.Python.3.12 -e
py -0p
py -3.12 --version
```
Python 3.12 was chosen conservatively for dependency compatibility; Python 3.14 was retained. We did not establish that 3.14 is incompatible.

**Viva:** Can multiple Python versions coexist? Yes.

### 007 — Environment activation
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python -m pip --version
where.exe python
```
- `.venv`: conventional environment directory name.
- Activation: adjusts the current shell to prioritize environment executables.
- PATH: directories searched for executable commands.
- `Scripts`: Windows environment executables and activation scripts.
- `Lib`: Python libraries and installed packages.
- `.ps1`: PowerShell script extension.
- `.\`: current directory prefix.
- `where.exe`: locates matching executables on the search path.
- `deactivate`: restores the previous shell environment.
- Execution policy: conditions governing PowerShell script execution.

If activation is blocked, a session-only option is `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`. This was not needed in our successful activation.

**Viva:** Does activation install Python? No; it selects the existing environment for the shell.

### 008 — Editor, frameworks and packages
- IDE: integrated development environment.
- Extension: add-on providing editor features.
- Command Palette: searchable VS Code commands (`Ctrl+Shift+P`).
- Debugging: finding and fixing program errors.
- Framework: reusable application structure and execution model.
- Streamlit: Python framework for interactive web apps.
- PyPI: Python Package Index.
- Transitive dependency: dependency required indirectly through another package.
- `--upgrade`: requests a package upgrade.
- `pip list`: lists installed packages and versions.

Select `Python: Select Interpreter` in VS Code and choose `.venv\Scripts\python.exe`.

**Viva:** Library vs framework? A library provides reusable functions; a framework also supplies an application structure and may control execution.

### 009 — Package installation
```powershell
python -m pip install --upgrade pip
python -m pip install streamlit
python -m streamlit --version
python -m pip list
```
- Direct dependency: explicitly requested package.
- Dependency resolution: selecting compatible package versions.
- `site-packages`: directory containing installed packages.
- Package version: identifier for a software release.
- Wheel (`.whl`): built Python distribution format.
- Cached download: previously downloaded package data reused by pip.

Observed versions: Streamlit 1.68.0, pandas 3.1.2, NumPy 2.5.5, pip 26.3.

**Viva:** Why did installing Streamlit install other packages? Streamlit requires dependencies, which pip resolves automatically.

### 010 — First web application
```python
import streamlit as st

st.set_page_config(page_title="CivicSignal", page_icon="🏙️", layout="wide")
st.title("🏙️ CivicSignal")
st.subheader("AI-Powered Public Complaint Intelligence System")
st.write("Welcome to CivicSignal!")
st.write("Report civic issues and help improve your community.")
```
```powershell
python -m streamlit run app.py
```
- Source code: human-readable program instructions.
- Import: makes module functionality available.
- Alias: alternative name (`st`).
- Function: reusable callable code.
- Parameter: named input in a function definition.
- Argument: value supplied to a function.
- Web server: software responding to web requests.
- Client: software requesting services, such as a browser.
- Localhost: hostname referring to the same computer.
- Port: logical network communication endpoint.
- URL: resource address.
- HTTP: web communication protocol.
- Hot reload: updating or rerunning after code changes without manually restarting the server.

Open http://localhost:8501. Stop the server with Ctrl+C.

**Viva:** Is the application publicly deployed? No. Running locally is not public deployment.

### 011 — Introduction to Git
```powershell
git init
git status
```
- Version control: tracking changes over time.
- Repository: project and its version history managed by Git.
- `.git`: internal repository metadata and history.
- Commit: recorded snapshot of staged changes.
- Tracked file: file known to Git's index.
- Untracked file: file not yet tracked.
- Local repository: repository on the computer.
- Remote repository: repository hosted elsewhere.

**Viva:** What does `git status` show? The state of the working tree and staging area.

### 012 — Git configuration and dependencies
```powershell
git branch -M main
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
git status
```
- Branch: independent line of development.
- Main: primary branch convention used in this project.
- `.gitignore`: rules for intentionally untracked files.
- Wildcard: pattern symbol such as `*` in `*.db`.
- Bytecode: intermediate Python instructions.
- Cache: stored data used to improve performance.
- Environment variable: configuration value supplied through the environment.
- `requirements.txt`: dependency specifications.
- `pip freeze`: outputs installed packages in requirements format.
- `>`: redirects output into a file.
- Version pinning: specifying exact versions using `==`.
- Reproducibility: ability to recreate a similar environment.

Ignore `.venv/`, Python caches, secrets, local database files and local editor settings. A requirements snapshot helps reproduce dependencies but does not guarantee identical behavior across platforms.

**Viva:** Why not upload `.venv`? It is large, machine-specific and can be recreated from dependency specifications.

### 013 — Staging and commits
```powershell
git config --global user.name
git config --global user.email
git add .
git status
git commit -m "Initial commit: Set up CivicSignal Streamlit application"
git log --oneline
```
- Working directory: editable project files.
- Staging area/index: selected changes for the next commit.
- `git add`: stages changes.
- `git commit`: records staged changes locally.
- Commit message: description of changes.
- Commit hash: commit identifier.
- Git identity: author name and email recorded in commits.
- HEAD: reference to the checked-out commit, normally through a branch.
- Clean working tree: no outstanding changes reported by status.
- `git log --oneline`: compact commit history.
- `root-commit`: first commit with no parent.

First commit: `1165815` (3 files, 40 insertions).

**Viva:** Difference between add and commit? Add prepares changes; commit records them.

### 014 — GitHub and remotes
```powershell
git remote add origin https://github.com/Rishu2913/CivicSignal.git
git remote -v
git push -u origin main
git status
```
- Remote: named connection to another repository.
- Origin: conventional primary remote name.
- Push: transfers local commits to a remote.
- Fetch: downloads remote history without integrating it into the current branch.
- Pull: fetches and integrates remote changes.
- Clone: creates a local copy of a repository.
- Upstream: associated remote tracking branch.
- Authentication: verifying identity.
- Public repository: visible to everyone.
- Private repository: restricted access.

**Viva:** Difference between commit and push? Commit records locally; push transfers commits remotely.

### 015 — Documentation
- Markdown: lightweight markup language (`.md`).
- README: introductory project documentation.
- Documentation: written explanation of software.
- Conventional Commits: structured commit message convention.
- `docs:`: documentation change prefix.
- Upstream tracking: association of local and remote branches.
- Git objects: internal representations of content, trees and commits.

```powershell
git add README.md
git commit -m "docs: Add CivicSignal project README"
git push
git status
```
Second commit: `c7c63fe` (README, 66 insertions). Markdown preview in VS Code: Ctrl+Shift+V.

**Viva:** Why is a README important? It explains purpose, setup, planned features and development status.

## Day 1 recap

Completed: project folder, environment, editor, Streamlit prototype, Git, GitHub and README. Learning notes are ready to add. No complaint submission, database, ML, duplicate detection or public deployment has been implemented yet.

### Daily workflow
```powershell
.\.venv\Scripts\Activate.ps1
python -m streamlit run app.py
# Stop with Ctrl+C before using the same terminal for Git commands.
git status
# Stage reviewed files, commit with a descriptive message, then push.
```

Never commit credentials or real citizens' personal complaint data. Review staged changes before pushing to the public repository.

## Day 2 — To be continued
Planned: organize the project and begin the complaint submission workflow.
