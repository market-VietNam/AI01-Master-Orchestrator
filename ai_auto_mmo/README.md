# AI01 Local PoC
Windows, Python 3.11 or 3.12. Run from this directory in PowerShell:
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe poc.py --id demo-001
```
Mock research and quality only. Expected source=mock, approved=false. SQLite stores checkpoints locally. No network model calls, publishing or paid API. Use a new ID for each independent test. Dependencies are version ranges pending compatibility testing. Next: verify GPU, Ollama, structured output, resume, deduplication, retry limits and budget stop. Do not commit secrets or actual business data.
