#!/usr/bin/env python3
"""vidIQ gratis: datos públicos de YouTube sin cuenta ni claves de API.

Uso (en Windows, sin instalar nada aparte de uv):
  uv run --with yt-dlp python yt_gratis.py <comando> ...

Comandos:
  canal <url_canal> [--n 30] [--shorts]      Videos recientes con vistas, promedio y "outliers" (≥3x).
  outliers <url1> <url2> ... [--n 30] [--shorts] [--min 3]
                                             Outliers de varios canales a la vez, ordenados por múltiplo.
  palabras "<semilla>" [--expandir]          Búsquedas reales del autocompletado de YouTube (es, CO).
                                             --expandir agrega semilla + a..z (como "keyword ideas").
  video <url_video>                          Ficha completa: vistas, likes, comentarios, fecha, etiquetas.
  subtitulos <url_video> [--idioma es]       Transcripción (subtítulos automáticos) como texto.

Notas:
- Solo usa datos públicos. No da el "volumen de búsqueda" exacto de vidIQ: el orden del
  autocompletado indica popularidad relativa, no números.
- Para Shorts usa la URL del canal; con --shorts lee la pestaña /shorts.
"""
import sys, json, re, statistics, string, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

try:
    sys.stdout.reconfigure(encoding="utf-8")  # consola de Windows
except Exception:
    pass


def _ydl(opts=None):
    try:
        import yt_dlp
    except ImportError:
        sys.exit("Falta yt-dlp. Ejecuta con:  uv run --with yt-dlp python yt_gratis.py ...")
    base = {"quiet": True, "no_warnings": True, "skip_download": True,
            # Títulos en su idioma original (sin traducción automática de YouTube)
            "http_headers": {"Accept-Language": "es-CO,es;q=0.9"},
            "extractor_args": {"youtube": {"lang": ["es"]}}}
    base.update(opts or {})
    return yt_dlp.YoutubeDL(base)


def _num(n):
    if n is None:
        return "—"
    for div, suf in ((1_000_000, "M"), (1_000, "K")):
        if n >= div:
            return f"{n / div:.1f}{suf}".replace(".0", "")
    return str(n)


def _url_canal(url, shorts):
    url = url.rstrip("/")
    if re.search(r"/(videos|shorts|streams)$", url):
        return url
    if not url.startswith("http"):
        url = "https://www.youtube.com/" + (url if url.startswith("@") else "@" + url)
    return url + ("/shorts" if shorts else "/videos")


def _vistas(url):
    try:
        with _ydl({"ignore_no_formats_error": True}) as y:
            return y.extract_info(url, download=False, process=False).get("view_count")
    except Exception:
        return None


def videos_canal(url, n=30, shorts=False):
    url = _url_canal(url, shorts)
    with _ydl({"extract_flat": "in_playlist", "playlistend": n}) as y:
        info = y.extract_info(url, download=False)
    canal = info.get("channel") or info.get("uploader") or info.get("title") or url
    vids = []
    for e in info.get("entries") or []:
        if not e:
            continue
        vids.append({
            "titulo": e.get("title") or "",
            "vistas": e.get("view_count"),
            "url": e.get("url") or f"https://www.youtube.com/watch?v={e.get('id')}",
            "canal": canal,
        })
    # La lista de Shorts ya no trae las vistas: se leen video por video
    faltan = [v for v in vids if v["vistas"] is None]
    with ThreadPoolExecutor(6) as ex:
        for v, vistas in zip(faltan, ex.map(_vistas, [v["url"] for v in faltan])):
            v["vistas"] = vistas
    if vids and all(v["vistas"] is None for v in vids):
        raise RuntimeError("YouTube no entregó las vistas de este canal; reintenta más tarde")
    con_vistas = [v["vistas"] for v in vids if isinstance(v["vistas"], int)]
    # Mediana: no se dispara con un solo video viral (vidIQ usa una idea parecida)
    base = statistics.median(con_vistas) if con_vistas else 0
    for v in vids:
        v["multiplo"] = (v["vistas"] / base) if base and isinstance(v["vistas"], int) else None
    return canal, base, vids


def cmd_canal(args):
    n, shorts = _opt(args, "--n", 30, int), "--shorts" in args
    url = _pos(args)[0]
    canal, base, vids = videos_canal(url, n, shorts)
    print(f"## {canal}: últimos {len(vids)} {'Shorts' if shorts else 'videos'}\n")
    print(f"Mediana de vistas: **{_num(int(base))}**. ⭐ = 3x o más (outlier).\n")
    print("| # | Vistas | Múltiplo | Título |\n|---|---:|---:|---|")
    for i, v in enumerate(vids, 1):
        m = v["multiplo"]
        marca = " ⭐" if m and m >= 3 else ""
        print(f"| {i} | {_num(v['vistas'])} | {f'{m:.1f}x' if m else '—'}{marca} | [{v['titulo'][:80]}]({v['url']}) |")


def cmd_outliers(args):
    n, shorts, minimo = _opt(args, "--n", 30, int), "--shorts" in args, _opt(args, "--min", 3.0, float)
    todos = []
    for url in _pos(args):
        try:
            canal, base, vids = videos_canal(url, n, shorts)
            todos += [v | {"base": base} for v in vids if v["multiplo"] and v["multiplo"] >= minimo]
            print(f"- {canal}: mediana {_num(int(base))}, {sum(1 for v in vids if v['multiplo'] and v['multiplo'] >= minimo)} outliers", file=sys.stderr)
        except Exception as e:
            print(f"- {url}: no se pudo leer ({str(e).splitlines()[0][:120]})", file=sys.stderr)
    todos.sort(key=lambda v: v["multiplo"], reverse=True)
    print(f"## Outliers (≥{minimo:g}x la mediana de su canal)\n")
    print("| Múltiplo | Vistas | Mediana canal | Canal | Título |\n|---:|---:|---:|---|---|")
    for v in todos:
        print(f"| {v['multiplo']:.1f}x | {_num(v['vistas'])} | {_num(int(v['base']))} | {v['canal']} | [{v['titulo'][:80]}]({v['url']}) |")
    if not todos:
        print("| — | — | — | — | Sin outliers con ese mínimo. Prueba --min 2 o más canales. |")


def _sugerencias(q, hl="es", gl="CO"):
    url = ("https://suggestqueries-clients6.youtube.com/complete/search?client=youtube&ds=yt"
           f"&hl={hl}&gl={gl}&ie=utf-8&oe=utf-8&q={urllib.parse.quote(q)}")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        crudo = r.read()
    try:
        data = crudo.decode("utf-8")
    except UnicodeDecodeError:
        data = crudo.decode("latin-1")
    # Respuesta JSONP: window.google.ac.h([consulta, [[sugerencia, 0, [...]], ...], {...}])
    try:
        cuerpo = json.loads(data[data.index("(") + 1: data.rindex(")")])
        return [x[0] for x in cuerpo[1]]
    except Exception:
        return []


def cmd_palabras(args):
    semilla = _pos(args)[0]
    print(f"## Búsquedas reales en YouTube para «{semilla}» (Colombia, español)\n")
    print("El orden refleja qué tan buscadas son, de más a menos (no hay números exactos).\n")
    base = _sugerencias(semilla)
    for i, s in enumerate(base, 1):
        print(f"{i}. {s}")
    if "--expandir" in args:
        vistas = set(base)
        print("\n### Ideas extra (semilla + letra)\n")
        for letra in string.ascii_lowercase:
            for s in _sugerencias(f"{semilla} {letra}"):
                if s not in vistas:
                    vistas.add(s)
                    print(f"- {s}")


def cmd_video(args):
    url = _pos(args)[0]
    with _ydl() as y:
        v = y.extract_info(url, download=False)
    f = v.get("upload_date") or ""
    fecha = f"{f[:4]}-{f[4:6]}-{f[6:]}" if len(f) == 8 else "—"
    print(f"## {v.get('title')}\n")
    print(f"- Canal: {v.get('channel')} ({_num(v.get('channel_follower_count'))} suscriptores)")
    print(f"- Publicado: {fecha} · Duración: {v.get('duration_string') or v.get('duration')}")
    print(f"- Vistas: {_num(v.get('view_count'))} · Likes: {_num(v.get('like_count'))} · Comentarios: {_num(v.get('comment_count'))}")
    vistas, likes = v.get("view_count") or 0, v.get("like_count") or 0
    if vistas:
        print(f"- Likes por cada 100 vistas: {100 * likes / vistas:.1f}")
    print(f"- Etiquetas: {', '.join(v.get('tags') or []) or '(ninguna pública)'}")
    hashtags = re.findall(r"#\w+", v.get("description") or "")
    print(f"- Hashtags en la descripción: {' '.join(dict.fromkeys(hashtags)) or '—'}")
    print(f"\n### Descripción\n\n{(v.get('description') or '').strip()[:1500]}")


def cmd_subtitulos(args):
    url, idioma = _pos(args)[0], _opt(args, "--idioma", "es", str)
    with _ydl() as y:
        v = y.extract_info(url, download=False)
    pistas = (v.get("subtitles") or {}) | (v.get("automatic_captions") or {})
    clave = next((k for k in pistas if k == idioma), None) or next((k for k in pistas if k.startswith(idioma)), None)
    if not clave:
        sys.exit(f"Sin subtítulos en '{idioma}'. Disponibles: {', '.join(sorted(pistas)[:20]) or 'ninguno'}")
    pista = next((p for p in pistas[clave] if p.get("ext") == "json3"), None)
    if not pista:
        sys.exit("No hay formato json3 para esos subtítulos.")
    with urllib.request.urlopen(pista["url"], timeout=30) as r:
        data = json.load(r)
    texto = " ".join("".join(s.get("utf8", "") for s in ev.get("segs") or []) for ev in data.get("events") or [])
    print(re.sub(r"\s+", " ", texto).strip())


def _pos(args):
    out, saltar = [], False
    for a in args:
        if saltar:
            saltar = False
            continue
        if a in ("--n", "--min", "--idioma"):
            saltar = True
            continue
        if not a.startswith("--"):
            out.append(a)
    if not out:
        sys.exit(__doc__)
    return out


def _opt(args, nombre, defecto, tipo):
    if nombre in args:
        i = args.index(nombre)
        if i + 1 < len(args):
            return tipo(args[i + 1])
    return defecto


if __name__ == "__main__":
    comandos = {"canal": cmd_canal, "outliers": cmd_outliers, "palabras": cmd_palabras,
                "video": cmd_video, "subtitulos": cmd_subtitulos}
    if len(sys.argv) < 2 or sys.argv[1] not in comandos:
        sys.exit(__doc__)
    comandos[sys.argv[1]](sys.argv[2:])
