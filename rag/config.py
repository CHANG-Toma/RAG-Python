from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DB_PATH = DATA_DIR / "faq.db"
ENV_PATH = PROJECT_ROOT / ".env"


def load_env() -> None:
    load_dotenv(ENV_PATH)
