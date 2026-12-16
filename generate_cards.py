from pathlib import Path

OUT = Path("assets/projects")
OUT.mkdir(parents=True, exist_ok=True)

projects = [
    {
        "file": "agent-trust",
        "category": "AI SECURITY / RESEARCH",
        "title": "Agent Trust Boundaries",
        "description": "Evaluating authorization and AI agent behavior.",
        "details": "840 decisions  /  140 scenarios  /  57 tests",
        "color": "#64DFBA",
    },
    {
        "file": "minimanus",
        "category": "AGENTIC AI",
        "title": "MiniManus",
        "description": "Multi-step AI research and task orchestration.",
        "details": "Research  /  Planning  /  Agent workflows",
        "color": "#93C5FD",
    },
    {
        "file": "document-intelligence",
        "category": "APPLIED AI / DATA",
        "title": "Document Intelligence",
        "description": "LLM-powered document understanding and retrieval.",
        "details": "Ingestion  /  Retrieval  /  Generation",
        "color": "#C4B5FD",
    }
]

for p in projects:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
        viewBox="0 0 800 180">
      <defs>
        <pattern id="grid" width="20" height="20"
          patternUnits="userSpaceOnUse">
          <path d="M20 0H0V20" fill="none"
            stroke="#263348" stroke-width=".4"/>
        </pattern>
      </defs>

      <rect width="800" height="180" rx="12" fill="#0B1220"/>
      <rect width="800" height="180" rx="12" fill="url(#grid)"/>
      <rect x="1" y="1" width="798" height="178" rx="12"
        fill="none" stroke="#334155"/>

      <rect x="24" y="25" width="3" height="30" rx="2"
        fill="{p['color']}"/>

      <text x="40" y="44" fill="{p['color']}"
        font-family="monospace" font-size="11"
        letter-spacing="2">{p['category']}</text>

      <text x="32" y="86" fill="#F1F5F9"
        font-family="Arial,sans-serif"
        font-size="28" font-weight="bold">{p['title']}</text>

      <text x="32" y="115" fill="#94A3B8"
        font-family="Arial,sans-serif"
        font-size="14">{p['description']}</text>

      <path d="M32 135H580" stroke="#334155"/>

      <text x="32" y="157" fill="{p['color']}"
        font-family="monospace"
        font-size="12">{p['details']}</text>

      <g stroke="{p['color']}" stroke-width="1.2"
        fill="none" opacity=".65">
        <path d="M630 50H680V90H750V130"/>
        <path d="M630 130H680V90"/>
        <circle cx="680" cy="90" r="15"/>
        <circle cx="630" cy="50" r="5"/>
        <circle cx="630" cy="130" r="5"/>
        <circle cx="750" cy="130" r="5"/>
        <circle cx="750" cy="50" r="5"/>
        <path d="M680 90L750 50"/>
      </g>
    </svg>'''

    path = OUT / f"{p['file']}.svg"
    path.write_text(svg)
    print(f"Created: {path}")
