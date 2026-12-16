import json
import urllib.request
from pathlib import Path
from html import escape

PROJECTS = [
    ("Agent Trust Boundaries",
     "hishita01/agent-trust-boundaries"),

    ("MiniManus",
     "BigDataSystemsTeam5/MiniManus"),

    ("Document Intelligence",
     "BigDataSystemsTeam5/LLM-Powered-Document-Intelligence-RAG-Pipeline-")
]

rows = []

for index, (name, repo) in enumerate(PROJECTS):
    request = urllib.request.Request(
        f"https://api.github.com/repos/{repo}",
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "Hishita-Engineering-Lab"
        }
    )

    with urllib.request.urlopen(request, timeout=20) as response:
        data = json.load(response)

    language = escape(data.get("language") or "Mixed")
    last_push = escape((data.get("pushed_at") or "Unknown")[:10])
    branch = escape(data.get("default_branch") or "Unknown")
    y = 78 + index * 65

    rows.append(f'''
      <rect x="25" y="{y}" width="750" height="55"
        rx="7" fill="#131D2D" stroke="#263348"/>

      <circle cx="43" cy="{y+19}" r="4" fill="#64DFBA"/>

      <text x="58" y="{y+23}" fill="#F1F5F9"
        font-family="Arial" font-size="15">
        {escape(name)}
      </text>

      <text x="58" y="{y+43}" fill="#94A3B8"
        font-family="monospace" font-size="11">
        {language} / {branch}
      </text>

      <text x="755" y="{y+33}" fill="#64DFBA"
        text-anchor="end" font-family="monospace"
        font-size="11">Last push: {last_push}</text>
    ''')

svg = f'''
<svg xmlns="http://www.w3.org/2000/svg"
  viewBox="0 0 800 310">

  <rect width="800" height="310" rx="12" fill="#0B1220"/>

  <text x="25" y="35" fill="#F1F5F9"
    font-family="Arial" font-size="22"
    font-weight="bold">
    Engineering Telemetry
  </text>

  <text x="25" y="57" fill="#94A3B8"
    font-family="monospace" font-size="11">
    PROJECT ACTIVITY / GITHUB REST API
  </text>

  {''.join(rows)}

  <text x="25" y="292" fill="#94A3B8"
    font-family="monospace" font-size="10">
    Automatically refreshed via GitHub Actions
  </text>
</svg>
'''

Path("assets").mkdir(exist_ok=True)
Path("assets/dashboard.svg").write_text(svg)

print("Engineering dashboard generated successfully.")
