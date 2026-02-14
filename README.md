# Flask Weather Lookup

Simple Flask app to enter a city and show current weather using OpenWeatherMap.

Setup

1. Create a virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Add your OpenWeatherMap API key to `.env`:

```
OPENWEATHER_API_KEY=your_key_here
```

4. Run the app:

```powershell
python app.py
```

Open http://127.0.0.1:5000/ in your browser.

Publishing / Handoff notes

- The project is ready for handoff. Before pushing to a remote Git host ensure you are authenticated with GitHub (VS Code sign-in, GitHub CLI `gh auth login`, or use an SSH key). If you see "Failed to authenticate to git remote" use the authentication options below.

Quick publish options

- VS Code GitHub sign-in: Command Palette → "GitHub: Sign in" or use the Accounts menu.
- GitHub CLI: `gh auth login` and follow prompts.
- HTTPS + PAT: create a Personal Access Token with `repo` scope and use it instead of your password when prompted.
- SSH: add your public key to GitHub and change remote URL:

```powershell
git remote set-url origin git@github.com:<your-username>/Flask.git
git push origin main
```

Troubleshooting

- If VS Code shows an authentication popup, click "Show Command Output" to see the git error details.
- Clear cached credentials in Windows Credential Manager if an old token is cached.
- The `.env` file contains your `OPENWEATHER_API_KEY` and is ignored by git by default.

Smoke test helper

You can run a local smoke test that calls the backend helper directly (no server required):

```powershell
.\.venv\Scripts\activate
python smoke_test.py London
```

