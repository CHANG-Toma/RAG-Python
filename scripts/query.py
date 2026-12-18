import os

from groq import Groq
from sqlitesearch import TextSearchIndex

from rag.config import DB_PATH, load_env
from rag.helper import FAQAssistant

load_env()

if not DB_PATH.is_file():
    raise SystemExit("Exécutez d'abord : uv run python scripts/sqlite_ingest.py")

llm_client = Groq()
index = TextSearchIndex(
    text_fields=["question", "answer", "section"],
    keyword_fields=["repository"],
    db_path=str(DB_PATH),
)
try:
    assistant = FAQAssistant(
        index=index,
        llm_client=llm_client,
        model=os.environ["GROQ_MODEL"],
    )
    print(assistant.answer("Quels sont les principaux modules du parcours IA ?")["answer"])
finally:
    index.close()
