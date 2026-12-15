"""Valide les fichiers de inbox/ et les range dans la bonne collection."""
import datetime, pathlib, re, unicodedata, yaml

REQUIS = {"agenda": ["titre", "date", "categorie"], "publications": ["titre", "auteurs", "annee"],
          "disques": ["titre", "annee"], "medias": ["titre", "format"]}

def slug(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]

def destination(f):
    texte = f.read_text(encoding="utf-8-sig")
    m = re.match(r"---\s*\n(.*?)\n---\s*(\n|$)", texte, re.S)
    if not m:
        raise ValueError("en-tête entre --- introuvable")
    d = yaml.safe_load(m.group(1)) or {}
    r = d.get("rubrique")
    if r not in REQUIS:
        raise ValueError(f"rubrique inconnue : {r}")
    manque = [c for c in REQUIS[r] if not d.get(c)]
    if manque:
        raise ValueError("champs manquants : " + ", ".join(manque))
    for c in ("date", "date_fin"):
        if d.get(c) and not isinstance(d[c], datetime.date):
            raise ValueError(f"{c} doit être au format AAAA-MM-JJ, sans guillemets")
    prefixe = d.get("date") or d.get("annee") or datetime.date.today()
    return pathlib.Path(f"_{r}") / f"{prefixe}-{slug(d['titre'])}.md"

for f in sorted(pathlib.Path("inbox").glob("*.md")):
    try:
        cible = destination(f)
        cible.parent.mkdir(exist_ok=True)
        f.replace(cible)
        print(f"OK {f.name} -> {cible}")
    except (ValueError, yaml.YAMLError) as e:
        print(f"::error file={f}::{e}")
