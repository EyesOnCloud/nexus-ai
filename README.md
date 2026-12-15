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

## AI reference branch (`final`)
This branch adds an AI workspace, deterministic mock support resolution, scoped read-only order tool, bounded native tool loop and opt-in direct Anthropic API. It is an early reference implementation, not the complete target product. No live calls occur in tests. No real transactions or authentication are implemented.

To run live mode only for designated labs, stop the server and run in a dedicated PowerShell 7 terminal:
```powershell
& .\.venv\Scripts\python.exe -m pip install -r requirements-ai.txt
$env:ANTHROPIC_API_KEY = Read-Host 'API key' -MaskInput
$env:ANTHROPIC_MODEL = Read-Host 'Approved Claude model ID'
$env:NEXUS_ALLOW_LIVE = '1'
.\scripts\start.ps1
```
Open `/workspace` and select live. Stop the server after the exercise, remove the three environment variables and restart Claude Code processes if they inherited them. Verify subscription authentication via `/status`. Pro is not an API entitlement.
```powershell
Remove-Item Env:ANTHROPIC_API_KEY,Env:ANTHROPIC_MODEL,Env:NEXUS_ALLOW_LIVE -ErrorAction SilentlyContinue
```
See `docs/ROADMAP.md` for remaining work.
