#!/usr/bin/env python3
"""Recopie les agents de .claude/agents/ (source unique) vers les autres outils.

- opencode : .opencode/agent/<nom>.md (mode subagent, outils traduits).
- Tous les outils (opencode, Codex, pi, etc.) : la liste des agents est écrite
  dans AGENTS.md entre les balises <!-- agents:debut --> et <!-- agents:fin -->,
  pour qu'un outil sans sous-agents puisse suivre la même procédure.

Usage : python3 -I scripts/sync_agents.py
"""
import pathlib, re

R = pathlib.Path(__file__).resolve().parent.parent
SRC = R / ".claude" / "agents"
OC = R / ".opencode" / "agent"
CORRESP = {"Bash": "bash", "Read": "read", "Write": "write", "Edit": "edit",
           "WebFetch": "webfetch", "WebSearch": "websearch", "Grep": "grep", "Glob": "glob"}
TOUS = ["bash", "read", "write", "edit", "webfetch", "grep", "glob"]


def lire(p):
    t = p.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", t, re.S)
    meta = dict(l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)
    meta = {k.strip(): v.strip() for k, v in meta.items()}
    return meta, m.group(2).strip()


def main():
    OC.mkdir(parents=True, exist_ok=True)
    lignes = []
    for p in sorted(SRC.glob("*.md")):
        meta, corps = lire(p)
        outils = [CORRESP[o.strip()] for o in meta.get("tools", "").split(",") if o.strip() in CORRESP]
        bloc = "\n".join(f"  {o}: {'true' if o in outils else 'false'}" for o in TOUS)
        (OC / p.name).write_text(
            "---\n# Généré par scripts/sync_agents.py depuis .claude/agents/ : ne pas modifier ici.\n"
            f"description: {meta['description']}\nmode: subagent\ntools:\n{bloc}\n---\n{corps}\n",
            encoding="utf-8")
        lignes.append(f"- **{meta['name']}** ({meta.get('model', 'modèle par défaut')} sous Claude Code) : "
                      f"{meta['description']} Procédure : `.claude/agents/{p.name}`.")
    a = R / "AGENTS.md"
    t = a.read_text(encoding="utf-8")
    t = re.sub(r"<!-- agents:debut -->.*?<!-- agents:fin -->",
               "<!-- agents:debut -->\n" + "\n".join(lignes) + "\n<!-- agents:fin -->", t, flags=re.S)
    a.write_text(t, encoding="utf-8")
    print(f"{len(lignes)} agents synchronisés")


if __name__ == "__main__":
    main()
