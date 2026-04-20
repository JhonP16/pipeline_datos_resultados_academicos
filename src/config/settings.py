from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os

try:
    dotenv_module = __import__("dotenv")
    dotenv_module.load_dotenv()
except Exception:
    # Permite ejecutar el proyecto aunque python-dotenv no este instalado.
    pass


@dataclass(frozen=True)
class Settings:
    env: str = os.getenv("ENV", "dev")
    batch_size: int = int(os.getenv("BATCH_SIZE", "500"))
    output_dir: Path = Path(os.getenv("OUTPUT_DIR", "data/raw"))
    publication_log_path: Path = Path(
        os.getenv("PUBLICATION_LOG_PATH", "data/logs/publication_log.jsonl")
    )

    enable_hf_enrichment: bool = (
        os.getenv("ENABLE_HF_ENRICHMENT", "false").strip().lower() == "true"
    )
    enable_gdrive_upload: bool = (
        os.getenv("ENABLE_GDRIVE_UPLOAD", "false").strip().lower() == "true"
    )
    enable_gsheets_export: bool = (
        os.getenv("ENABLE_GSHEETS_EXPORT", "false").strip().lower() == "true"
    )

    hf_model_name: str = os.getenv("HF_MODEL_NAME", "distilgpt2")
    hf_max_new_tokens: int = int(os.getenv("HF_MAX_NEW_TOKENS", "24"))

    google_service_account_json: str = os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON", "")
    gdrive_folder_id: str = os.getenv("GDRIVE_FOLDER_ID", "")

    gsheets_spreadsheet_id: str = os.getenv("GSHEETS_SPREADSHEET_ID", "")
    gsheets_worksheet: str = os.getenv("GSHEETS_WORKSHEET", "gold_kpis")

    databricks_host: str = os.getenv("DATABRICKS_HOST", "")
    databricks_token: str = os.getenv("DATABRICKS_TOKEN", "")
    databricks_job_id: str = os.getenv("DATABRICKS_JOB_ID", "")


def get_settings() -> Settings:
    return Settings()
