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

### 016 — Git line endings
LF is a Unix-style newline; CRLF is the Windows convention. Git may warn about conversion according to its configuration. A warning is not necessarily an error; cross-platform compatibility means code can work across operating systems.

## Day 2 — Complaint submission system

### 017 — Modular architecture
A module is a Python file; a package groups modules (here using `__init__.py`). Modular programming separates responsibilities instead of using one monolithic file. `app.py` is the entry point; `views/` handles presentation, `services/` handles business logic, and `utils/` contains reusable helpers. A future data access layer will handle SQLite. Separation of concerns improves maintainability, scalability and reuse.

```powershell
mkdir views
mkdir services
mkdir utils
New-Item -Path views\__init__.py -ItemType File
New-Item -Path services\__init__.py -ItemType File
New-Item -Path utils\__init__.py -ItemType File
Get-ChildItem views, services, utils -Recurse
```
`-Recurse` traverses nested directories; zero length means an empty file.

### 018 — Reusable functions
```python
def clean_text(text):
    return text.strip()
```
`def` defines a function; a parameter receives an argument. Indentation defines its body. A method is an operation associated with an object. `strip()` removes leading and trailing whitespace, not internal spaces. `return` gives a value to the caller; `print` displays it. Text preprocessing prepares text for further use.

### 019 — Imports and REPL
`from utils.helpers import clean_text` is an absolute import using dot notation. REPL means Read-Evaluate-Print Loop, an interactive Python shell started with `python` and exited with `exit()`. A test case specifies inputs and expected outputs; an edge case checks unusual inputs.

### 020 — Debugging imports
Debugging identifies and fixes defects. An exception signals an execution problem; a traceback shows the call path and error. ImportError can arise from circular imports, including a module importing itself while partially initialized. Keep the helper definition in helpers.py and import it from other modules, not itself.

### 021 — Form design
Requirement analysis defines what a feature must do. A form groups widgets (interactive UI elements). Required fields must be supplied; optional fields may be omitted. A UI mockup previews the design. CivicSignal requires title, description and location; supporting image is optional. Classification is planned to be automatic.

### 022 — Streamlit widgets
`st.header()` displays a heading; `st.write()` displays information. `st.text_input()` returns single-line text; `st.text_area()` returns multiline text. Rendering means displaying UI. Variables are names bound to values using `=`; function calls execute functions.

### 023 — Module integration
`from views.complaint_form import show_complaint_form` imports the function; `show_complaint_form()` invokes it. Execution flow is the order of instructions. `st.divider()` visually separates sections. Integration connects separate modules.

### 024 — File uploads
`st.file_uploader(..., type=["jpg", "jpeg", "png"])` accepts selected extensions and returns an UploadedFile object or `None` (absence of a value). An object is an instance of a class; attributes include `.name`, `.type` (MIME type) and `.size` (bytes). `.getvalue()` returns binary contents. Extension filtering does not prove image content is valid.

### 025 — Forms and submission
`with st.form("complaint_form"):` uses a context manager to group widgets under a unique key. Form inputs are batched until submission. `st.form_submit_button()` returns a Boolean, True during the submission rerun. `if` controls conditional execution; `st.info()` displays information. Event handling responds to user actions; a rerun executes the script again.

### 026 — Data verification
Verify collected values against expected inputs using temporary debug output. `is not None` checks identity before accessing image attributes; otherwise an AttributeError could occur. `else` handles a false condition; nested conditionals are conditions inside conditions. Negative tests exercise invalid inputs; runtime errors occur during execution.

### 027 — User input processing
Raw input is original data; processed input is transformed data. Data cleaning removes unwanted inconsistencies. Leading and trailing whitespace can be removed using the shared helper. Code reuse centralizes behavior; data preservation keeps original text. Data flow describes movement between components.

### 028 — Validation and business logic
Validation checks requirements; cleaning transforms data. Business logic defines application rules; the service layer implements them. Data integrity concerns accuracy and consistency. Layered architecture separates responsibilities; loose coupling reduces dependencies and high cohesion groups related responsibilities. Current rules reject empty or whitespace-only required fields.

### 029 — Validation function
```python
from utils.helpers import clean_text

def validate_complaint(title, description, location):
    errors = []
    if not clean_text(title):
        errors.append("Complaint title is required.")
    if not clean_text(description):
        errors.append("Complaint description is required.")
    if not clean_text(location):
        errors.append("Location is required.")
    return errors
```
A list is an ordered mutable collection; append adds an element. Truthiness is Boolean evaluation: empty strings and lists are falsy. `not` reverses truthiness. Independent if statements collect all errors. A pure function has no external side effects and produces results from inputs. Empty error list means validation passed.

### 030 — Independent testing
Unit testing checks individual components. Positive tests use valid inputs; negative tests use invalid inputs; edge cases include whitespace-only strings. Compare actual with expected output. Manual tests are performed by a person rather than an automated test script.

### 031 — Validation integration
`if errors:` checks whether the list is nonempty. `for error in errors:` iterates over messages. `st.error()` displays errors; `st.success()` displays success. Control flow determines which instructions execute. Only valid submissions proceed to storage.

### 032 — State management
State represents current application data. Stateless behavior does not retain previous execution data; stateful behavior does. A session is a period of user interaction. Ordinary local variables are recreated on rerun. Initialization assigns a starting value; a counter tracks occurrences; increment increases it. Persistence means retaining data beyond an operation.

### 033 — Session state implementation
```python
if "count" not in st.session_state:
    st.session_state.count = 0
if st.button("Increment"):
    st.session_state.count += 1
```
A key identifies a value. `in` and `not in` test membership; conditional initialization avoids resetting existing state. `+=` is augmented assignment. In-memory storage is temporary; session isolation separates users. Session state survives normal reruns but is not permanent storage.

### 034 — Dictionaries and complaint storage
A dictionary is a mutable collection of key-value pairs. A list of dictionaries stores records; list indices start at zero. `len()` counts elements. A conditional expression selects a value based on a condition. A default value is predefined; complaint lifecycle describes stages from submission to resolution.
```python
if "complaints" not in st.session_state:
    st.session_state.complaints = []
# After validation:
complaint = {
    "title": title,
    "description": description,
    "location": location,
    "image_name": image.name if image is not None else None,
    "status": "Pending"
}
st.session_state.complaints.append(complaint)
```
Original text is retained; cleaned text is used for validation. Only the image filename is retained in the record.

### 035 — Session lifecycle and cleanup
A session lifecycle spans creation to termination. Volatile storage does not guarantee retention; nonvolatile storage retains data without continuous power. Refreshing the browser generally resets Streamlit session state. Code cleanup removes temporary files. End-to-end workflow spans input through output.
```powershell
Remove-Item -Path session_demo.py
Test-Path session_demo.py
git status
```
Test-Path returned False, confirming demo file deletion. Git status showed modified app.py and untracked services/, utils/, views/.

### 036 — Software testing
Integration testing checks component interactions; functional testing checks requirements; end-to-end testing checks the complete workflow; regression testing checks existing features after changes. A test suite groups cases; a report records results. Coverage describes behavior exercised; pass rate is the percentage passed. A defect is incorrect behavior; test isolation prevents unintended state carryover.

| ID | Manual test | Reported result |
|---|---|---|
| TC01 | Valid complaint without image | Pass |
| TC02 | Valid complaint with image | Pass |
| TC03 | All fields empty | Pass |
| TC04 | Missing title | Pass |
| TC05 | Missing description | Pass |
| TC06 | Missing location | Pass |
| TC07 | Whitespace-only inputs | Pass |
| TC08 | Valid inputs with extra spaces | Pass |
| TC09 | Multiple complaint retention | Pass |
| TC10 | Browser refresh behavior | Pass |

User-reported results: 10/10 passed; no independent automated test run.

## Day 2 recap
Implemented modular complaint form, text cleaning, validation and temporary session storage. Remaining limitations: no SQLite persistence, unique IDs, timestamps, image content storage or validation, AI classification or duplicate detection. Debug record display remains; cleaning is redundant during validation. Documentation and Git commit/push are pending.
