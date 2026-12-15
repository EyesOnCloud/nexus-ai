# NexusAI | Start
A local enterprise training sandbox for Claude certifications. This first runnable baseline includes seeded SQLite records, dashboard, module views, REST reads and ticket creation. Other CRUD, authentication, enterprise deployment and complete certification coverage are future work. No API key needed. Use Claude Pro separately in Claude Code or VS Code.

## Windows quick start
Install Git, Python 3.12, VS Code and PowerShell. From the repository root:
```powershell
.\scripts\setup.ps1
.\scripts\start.ps1
```
Open http://127.0.0.1:8000 and http://127.0.0.1:8000/docs. Run `.\scripts\test.ps1` in another terminal. If scripts are blocked, run `py -3.12 -m venv .venv`, then `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.\.venv\Scripts\python.exe -m uvicorn app.main:app`.

This application has no authentication and must remain on localhost with synthetic data only. To reset, stop the server and delete `data/nexus.db` (destroys local changes). It will reseed on startup.
