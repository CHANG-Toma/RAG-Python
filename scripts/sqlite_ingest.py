from sqlitesearch import TextSearchIndex

from rag.config import DATA_DIR, DB_PATH
from rag.ingest import load_faq_data

DATA_DIR.mkdir(parents=True, exist_ok=True)

if DB_PATH.exists():
    raise SystemExit(
        f"{DB_PATH.name} existe déjà dans data/. "
        "Supprimez-le ou choisissez un nouveau fichier pour réindexer."
    )

documents = [doc for doc in load_faq_data() if doc["repository"] == "ia"]
if not documents:
    raise SystemExit("Aucun document pour ce cours : index non créé.")

index = TextSearchIndex(
    text_fields=["question", "answer", "section"],
    keyword_fields=["repository"],
    db_path=str(DB_PATH),
)
try:
    for doc in documents:
        index.add(doc)
    print("Documents indexés :", index.count())
    print("Base créée :", DB_PATH)
finally:
    index.close()
