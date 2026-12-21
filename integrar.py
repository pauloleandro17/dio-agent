"""Integra a extensão em um clone existente, preservando a base."""
from pathlib import Path
import shutil
import sys

src = Path(__file__).resolve().parent
dst = Path(sys.argv[1]).resolve()
if dst == src or not (dst / "AGENTS.md").is_file() or not (dst / "agent/persona.md").is_file():
    raise SystemExit("Informe a raiz de um clone distinto do DIO Agent.")
a = dst / "AGENTS.md"
s = a.read_text(encoding="utf-8")
row = "| Análise de vulnerabilidades | solicita revisão de código, configuração ou risco | `skills/vulnerability-analysis/SKILL.md` |"
if row not in s:
    lines = s.splitlines()
    indexes = [i for i, line in enumerate(lines) if "skills/ai-builder-path/SKILL.md" in line and "|" in line]
    if not indexes: raise SystemExit("Tabela upstream mudou: revise AGENTS.md manualmente.")
    lines.insert(indexes[-1]+1, row)
    s = "\n".join(lines) + "\n"
    s += "\n## Extensão de segurança\nLeia `agent/knowledge/security-basics.md` para análises de segurança.\n"
    a.write_text(s, encoding="utf-8")
p = dst / "agent/persona.md"
addition = (src / "agent/persona.md").read_text(encoding="utf-8")
old = p.read_text(encoding="utf-8")
if addition not in old: p.write_text(old + "\n\n" + addition, encoding="utf-8")
if not (dst / "README-upstream.md").exists(): shutil.copy2(dst / "README.md", dst / "README-upstream.md")
for name in ["skills/vulnerability-analysis", "agent/knowledge/security-basics.md", "app.py", "app_corrigido.py", "test_app.py", "docs-security", "images", "integrar.py", "README.md"]:
    origin, target = src / name, dst / name
    target.parent.mkdir(parents=True, exist_ok=True)
    if origin.is_dir(): shutil.copytree(origin, target, dirs_exist_ok=True)
    else: shutil.copy2(origin, target)
print("Integração concluída. Revise git diff antes de publicar.")
