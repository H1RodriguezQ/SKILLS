"""Filtro ATS: compara las palabras clave de una oferta con un CV antes de postular.

Uso:
  python filtro_ats.py oferta.md cv.yaml [--maestro cv-maestro.yaml]

Dice qué habilidades pide la oferta, cuáles ya están en el CV, cuáles faltan
y, de las que faltan, cuáles sí están en el CV maestro (agrégalas: son verdad)
o no las tiene Henry (no inventarlas). Lista también los requisitos excluyentes
para revisarlos a mano.
shortcut: diccionario fijo de habilidades; si una oferta pide algo que no está
en HABILIDADES, agrégalo aquí.
"""
import re
import sys
import unicodedata
from pathlib import Path

# habilidad -> formas en que la escriben las ofertas y los CV (sin tildes, minúsculas)
HABILIDADES = {
    "Python": ["python"], "Java": ["java"], "JavaScript": ["javascript", "js", "es6"],
    "TypeScript": ["typescript", "ts"], "C#": ["c#", ".net", "dotnet"], "C/C++": ["c\\+\\+", "c/c\\+\\+", "cpp"],
    "PHP": ["php"], "Dart": ["dart"], "Kotlin": ["kotlin"], "Swift": ["swift"], "Go": ["golang"],
    "SQL": ["sql", "mysql", "postgresql", "postgres", "sql server", "bases de datos relacionales"],
    "NoSQL": ["nosql", "mongodb", "firestore"], "R": ["lenguaje r", "rstudio"],
    "HTML/CSS": ["html", "html5", "css", "css3"], "React": ["react", "reactjs", "react.js"],
    "Angular": ["angular"], "Vue": ["vue"], "Node.js": ["node", "nodejs", "node.js", "express"],
    "Flutter": ["flutter"], "Android": ["android"], "iOS": ["ios"], "Spring": ["spring", "spring boot"],
    "Django/Flask": ["django", "flask", "fastapi"], "Laravel": ["laravel"], "Bootstrap": ["bootstrap"],
    "Firebase": ["firebase"], "AWS": ["aws", "amazon web services"], "Azure": ["azure"],
    "GCP": ["gcp", "google cloud"], "Docker": ["docker", "contenedores"], "Kubernetes": ["kubernetes", "k8s"],
    "Serverless": ["serverless", "funciones en la nube", "cloud functions", "lambda"],
    "Git": ["git", "github", "gitlab", "control de versiones"], "Linux": ["linux", "bash", "shell"],
    "APIs REST": ["api", "apis", "rest", "restful", "servicios web"], "Pruebas/QA": ["qa", "testing", "pruebas de software", "pruebas unitarias", "pruebas automatizadas", "mstest", "pytest", "junit", "selenium", "tester"],
    "Scrum/Ágil": ["scrum", "agil", "agile", "kanban", "jira"], "Power BI": ["power bi", "powerbi"],
    "Excel": ["excel", "hojas de calculo", "spreadsheet", "spreadsheets"], "Tableau": ["tableau"],
    "Pandas/NumPy": ["pandas", "numpy"], "Machine Learning": ["machine learning", "aprendizaje automatico", "scikit-learn", "sklearn", "xgboost", "modelos predictivos"],
    "Deep Learning": ["deep learning", "tensorflow", "pytorch", "keras", "redes neuronales"],
    "IA generativa/LLM": ["ia generativa", "genai", "llm", "llms", "prompt", "chatgpt", "openai", "claude"],
    "Inteligencia artificial": ["inteligencia artificial", "ia", "ai"], "Análisis de datos": ["analisis de datos", "data analysis", "analitica", "analytics", "jupyter"],
    "ETL": ["etl", "pipelines de datos"], "Estadística": ["estadistica", "statistics"],
    "Automatización": ["automatizacion", "automation", "rpa", "apps script", "power automate"],
    "Soporte TI": ["soporte tecnico", "soporte ti", "mesa de ayuda", "help desk", "helpdesk", "service desk"],
    "Redes": ["redes", "networking", "tcp/ip", "cisco"], "Ciberseguridad": ["ciberseguridad", "seguridad informatica", "cybersecurity"],
    "SAP": ["sap"], "Salesforce": ["salesforce"], "GPU/CUDA": ["gpu", "cuda", "computacion paralela", "parallel computing"],
    "MS Project": ["ms project", "microsoft project"], "Office": ["office", "microsoft office", "word", "powerpoint"],
    "Inglés": ["ingles", "english"], "Portugués": ["portugues", "portuguese"],
    "Atención al cliente": ["atencion al cliente", "servicio al cliente", "customer service"],
    "Trabajo en equipo": ["trabajo en equipo", "teamwork"], "Comunicación": ["comunicacion asertiva", "comunicacion efectiva"],
}
EXCLUYENTE = re.compile(r"indispensable|obligatori|excluyente|requisito|imprescindible|must|required|minimum qualif", re.I)


def normalizar(texto: str) -> str:
    sin_tildes = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return sin_tildes.lower()


def encontradas(texto: str) -> set[str]:
    t = normalizar(texto)
    return {h for h, formas in HABILIDADES.items()
            if any(re.search(rf"(?<![\w+#]){f}(?![\w+#])", t) for f in formas)}


def leer(ruta: str) -> str:
    p = Path(ruta)
    if p.suffix.lower() == ".pdf":
        from pypdf import PdfReader  # pip install pypdf
        return "\n".join(pag.extract_text() or "" for pag in PdfReader(p).pages)
    return p.read_text(encoding="utf-8")


def main(args: list[str]) -> int:
    if len(args) < 2:
        print(__doc__)
        return 2
    maestro = args[args.index("--maestro") + 1] if "--maestro" in args else None
    oferta_txt, cv_txt = leer(args[0]), leer(args[1])
    pide, tiene = encontradas(oferta_txt), encontradas(cv_txt)
    en_maestro = encontradas(leer(maestro)) if maestro else set()
    lineas_excl = [l.strip() for l in oferta_txt.splitlines() if EXCLUYENTE.search(l)]
    obligatorias = encontradas("\n".join(lineas_excl)) & pide

    if not pide:
        print("No reconocí habilidades en la oferta: agrégalas a HABILIDADES o revisa a mano.")
        return 1
    ok, faltan = sorted(pide & tiene), sorted(pide - tiene)
    pct = round(100 * len(ok) / len(pide))
    print(f"Coincidencia de palabras clave: {pct}% ({len(ok)}/{len(pide)})")
    print("  En el CV:", ", ".join(ok) or "-")
    for h in faltan:
        marca = "OBLIGATORIA" if h in obligatorias else "deseable"
        if h in en_maestro:
            print(f"  FALTA ({marca}): {h} -> está en el CV maestro, agrégala a este CV")
        else:
            print(f"  FALTA ({marca}): {h} -> no está en tu CV maestro; no la inventes")
    if lineas_excl:
        print("Requisitos excluyentes (revisar a mano: semestre, aval, contrato SENA, ciudad):")
        for l in lineas_excl:
            print("  -", l)
    no_cumple = [h for h in faltan if h in obligatorias and h not in en_maestro]
    arreglable = [h for h in faltan if h in en_maestro]
    if no_cumple:
        veredicto = "NO POSTULAR (o avisar a Henry): falta lo obligatorio " + ", ".join(no_cumple)
    elif arreglable or pct < 70:
        veredicto = "AJUSTAR CV antes de enviar" + (": agrega " + ", ".join(arreglable) if arreglable else " (menos de 70%)")
    else:
        veredicto = "LISTO PARA ENVIAR"
    print("Veredicto:", veredicto)
    return 0


if __name__ == "__main__":
    # autocomprobación mínima del emparejador
    assert encontradas("Manejo de C++ y JavaScript") == {"C/C++", "JavaScript"}
    assert "Java" not in encontradas("JavaScript"), "Java no debe salir de JavaScript"
    assert "Excel" in encontradas("automatización con hojas de cálculo")
    assert "Pruebas/QA" not in encontradas("pruebas por correo")
    sys.exit(main(sys.argv[1:]))
