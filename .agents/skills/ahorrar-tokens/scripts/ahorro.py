"""Uso: ahorro.py | ahorro.py apagar "Conector" | ahorro.py prender "Conector" | ahorro.py probar"""
import collections, json, re, subprocess, sys
from pathlib import Path

CLAUDE = Path.home() / ".claude"
AJUSTES = CLAUDE / "settings.json"


def cambiar(datos, nombre, apagar):
    entrada = {"serverName": f"claude.ai {nombre}"}
    lista = [x for x in datos.get("deniedMcpServers", []) if x != entrada]
    datos["deniedMcpServers"] = lista + [entrada] if apagar else lista
    return datos


def contexto(u):
    return sum(u.get(k) or 0 for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))


def medir():
    chats, usos = [], collections.Counter()
    for f in CLAUDE.glob("projects/*/*.jsonl"):
        respuestas, herramientas = {}, {}
        for linea in f.open(encoding="utf-8", errors="ignore"):
            try:
                d = json.loads(linea)
            except ValueError:
                continue
            m = d.get("message") if isinstance(d, dict) else None
            if not isinstance(m, dict):
                continue
            c = m.get("content")
            if isinstance(c, str):
                for x in re.findall(r"<command-name>/?([\w-]+):", c):
                    usos[x] += 1
            if d.get("type") != "assistant":
                continue
            # Una respuesta ocupa varias líneas con el mismo id: se cuenta una vez.
            if m.get("usage") and contexto(m["usage"]):
                respuestas[m.get("id")] = contexto(m["usage"])
            for b in c if isinstance(c, list) else []:
                if b.get("type") == "tool_use":
                    herramientas[b["id"]] = b
        for b in herramientas.values():
            i = b.get("input") or {}
            if b["name"].startswith("mcp__"):
                usos[b["name"].split("__")[1]] += 1
            elif b["name"] in ("Skill", "Agent"):
                usos[str(i.get("skill") or i.get("subagent_type")).split(":")[0]] += 1
        if respuestas:
            v = list(respuestas.values())
            chats.append((sum(v), len(v), v[0], max(v), f.parent.name[-30:]))

    print("CHATS QUE MÁS GASTAN\n  leídos (M)  respuestas  arranque    máximo  carpeta")
    for t, n, a, mx, p in sorted(chats, reverse=True)[:10]:
        print(f"  {t/1e6:10.1f}  {n:10}  {a:8,}  {mx:8,}  {p}")

    print("\nPLUGINS ENCENDIDOS (usos)")
    r = subprocess.run("claude plugin list --json", shell=True, capture_output=True, text=True, encoding="utf-8")
    try:
        plugins = json.loads(r.stdout)
    except ValueError:
        sys.exit("No se pudo leer la lista de plugins: " + r.stderr)
    for p in plugins:
        if p.get("enabled") and not p["id"].endswith("@builtin"):
            n = p["id"].split("@")[0]
            print(f"  {sum(v for k, v in usos.items() if k == n or k.startswith(f'plugin_{n}_')):4}  {p['id']}")
    print("  (0 usos no siempre es inútil: ponytail y security-guidance trabajan solos)")

    print("\nCONECTORES DE CLAUDE.AI USADOS")
    for k, v in usos.most_common():
        if k.startswith("claude_ai_"):
            print(f"  {v:4}  {k[10:].replace('_', ' ')}")
    apagados = json.loads(AJUSTES.read_text(encoding="utf-8")).get("deniedMcpServers", [])
    print("Apagados:", ", ".join(x.get("serverName", "?").replace("claude.ai ", "") for x in apagados) or "ninguno")
    print("Los demás conectados se ven con: claude mcp list")


def probar():
    d = cambiar({"theme": "dark"}, "Notion", True)
    assert cambiar(d, "Notion", True)["deniedMcpServers"] == [{"serverName": "claude.ai Notion"}]
    assert cambiar(d, "Notion", False) == {"theme": "dark", "deniedMcpServers": []}
    assert contexto({"input_tokens": 1, "cache_read_input_tokens": 2, "cache_creation_input_tokens": None}) == 3
    print("OK")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if not a:
        medir()
    elif a == ["probar"]:
        probar()
    elif len(a) == 2 and a[0] in ("apagar", "prender"):
        texto = AJUSTES.read_text(encoding="utf-8")
        nuevo = json.dumps(cambiar(json.loads(texto), a[1], a[0] == "apagar"), indent=2, ensure_ascii=False)
        AJUSTES.with_suffix(".json.bak").write_text(texto, encoding="utf-8")
        AJUSTES.write_text(nuevo + "\n", encoding="utf-8")
        print(f"{a[1]}: {a[0]} listo. Abre un chat nuevo.")
    else:
        sys.exit(__doc__)
