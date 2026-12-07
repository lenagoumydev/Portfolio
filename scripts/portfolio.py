#!/usr/bin/env python3
"""Outil du portfolio (bibliothèque standard uniquement).

  python scripts/portfolio.py new <dossier> --title "..." --category reseau \
         --summary "..." --stack "Cisco IOS,VLAN"   # crée le projet + met à jour le README
  python scripts/portfolio.py build                  # régénère la liste de projets du README
  python scripts/portfolio.py check                  # vérifie dossiers, README et images
"""
import argparse, json, sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "projects.json"
README = ROOT / "README.md"
TEMPLATE = ROOT / "templates" / "PROJECT_README.md"
START, END = "<!-- PROJECTS:START -->", "<!-- PROJECTS:END -->"
BASE = "https://github.com/lenagoumydev/Portfolio/tree/main/"


def load():
    return json.loads(DATA.read_text(encoding="utf-8"))


def save(data):
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def badge(text, color="2C5F8A"):
    t = quote(text.replace("-", "--").replace("_", "__"), safe="")
    return f"![{text}](https://img.shields.io/badge/{t}-{color}?style=flat-square)"


def render(data):
    out = []
    for cat in data["categories"]:
        items = [p for p in data["projects"] if p["category"] == cat["id"]]
        if not items:
            continue
        out += [f"### {cat['title']}", "", "| Projet | Description | Stack |", "|---|---|---|"]
        for p in items:
            link = f"[**{p['title']}**]({BASE}{quote(p['path'])})"
            stack = " ".join(badge(s) for s in p.get("stack", []))
            out.append(f"| {link} | {p['summary']} | {stack} |")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def build():
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        sys.exit(f"Marqueurs {START} / {END} introuvables dans README.md")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    README.write_text(f"{head}{START}\n\n{render(load())}\n{END}{tail}", encoding="utf-8")
    print("README.md mis à jour")


def check():
    ok = True
    for p in load()["projects"]:
        d = ROOT / p["path"]
        if not d.is_dir():
            print(f"✗ dossier manquant : {p['path']}"); ok = False; continue
        if not any((d / n).exists() for n in ("README.md", "Ex article/README.md")):
            print(f"⚠ pas de README dans {p['path']}")
        if p.get("image") and not (ROOT / p["image"]).exists():
            print(f"✗ image introuvable : {p['image']}"); ok = False
    known = {p["path"] for p in load()["projects"]}
    for d in sorted(ROOT.iterdir()):
        if d.is_dir() and not d.name.startswith((".", "_")) and d.name not in known | {"templates", "scripts", "docs"}:
            print(f"ℹ dossier non listé dans projects.json : {d.name}")
    print("OK" if ok else "Des erreurs sont à corriger"); sys.exit(0 if ok else 1)


def new(a):
    data = load()
    if a.category not in {c["id"] for c in data["categories"]}:
        sys.exit("Catégorie inconnue. Choix : " + ", ".join(c["id"] for c in data["categories"]))
    target = ROOT / a.folder
    if target.exists():
        sys.exit(f"{a.folder} existe déjà")
    (target / "docs" / "images").mkdir(parents=True)
    stack = [s.strip() for s in a.stack.split(",") if s.strip()]
    text = TEMPLATE.read_text(encoding="utf-8")
    for k, v in {
        "{{title}}": a.title, "{{summary}}": a.summary, "{{slug}}": a.folder, "{{path}}": a.folder,
        "{{status_badge}}": quote(a.status), "{{stack_badges}}": " ".join(badge(s) for s in stack),
        "{{skills}}": " ".join(f"`{s}`" for s in stack),
    }.items():
        text = text.replace(k, v)
    (target / "README.md").write_text(text, encoding="utf-8")
    (target / "docs" / "images" / ".gitkeep").touch()
    data["projects"].append({"path": a.folder, "category": a.category, "title": a.title,
                             "summary": a.summary, "stack": stack, "status": a.status})
    save(data); build()
    print(f"Projet créé : {a.folder}/README.md — complète-le, puis git add/commit.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new"); n.add_argument("folder")
    n.add_argument("--title", required=True); n.add_argument("--category", default="reseau")
    n.add_argument("--summary", default="À compléter."); n.add_argument("--stack", default="")
    n.add_argument("--status", default="En cours")
    sub.add_parser("build"); sub.add_parser("check")
    a = ap.parse_args()
    {"new": lambda: new(a), "build": build, "check": check}[a.cmd]()
