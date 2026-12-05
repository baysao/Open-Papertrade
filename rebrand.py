"""Host-only rebrand (git-excluded): 'Open Papertrade' -> 'Học Giao Dịch' on every user-visible
surface (frontend, admin, emails, 2FA issuer). Idempotent; re-run after a git pull.
Not touched: HTTP headers sent to OpenRouter (must stay ASCII), demo seed emails, migrations."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
TARGETS = [ROOT / "frontend-ui/src", ROOT / "backend/users", ROOT / "backend/config"]
SKIP = {"seed_demo_cast.py", "llm.py"}
EXT = {".ts", ".tsx", ".py", ".html"}
RULES = [
    ("#OpenPaperTrade", "#HocGiaoDich"),
    ("OPEN PAPERTRADE", "HỌC GIAO DỊCH"),
    ("Open Papertrade", "Học Giao Dịch"),
    (re.compile(r"^(\s*)OPEN(\s*)$", re.M), r"\1HỌC\2"),
    (re.compile(r"^(\s*)PAPERTRADE(\s*)$", re.M), r"\1GIAO DỊCH\2"),
    (re.compile(r">OPEN<"), ">HỌC<"),
    (re.compile(r">PAPERTRADE<"), ">GIAO DỊCH<"),
]
changed = 0
for base in TARGETS:
    for f in base.rglob("*"):
        if f.suffix not in EXT or f.name in SKIP or "migrations" in f.parts or ".venv" in f.parts:
            continue
        s = f.read_text(encoding="utf-8")
        t = s
        for a, b in RULES:
            t = a.sub(b, t) if hasattr(a, "sub") else t.replace(a, b)
        if t != s:
            f.write_text(t, encoding="utf-8")
            changed += 1
            print("rebranded", f.relative_to(ROOT))
print(f"{changed} file(s) changed")
