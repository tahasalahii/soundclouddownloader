import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    bot_token: str
    webhook_url: str
    webhook_path: str
    webapp_host: str
    webapp_port: int
    webhook_secret: str | None
    download_dir: str


def load_config() -> Config:
    bot_token = os.getenv("BOT_TOKEN", "").strip()
    webhook_url = os.getenv("WEBHOOK_URL", "").strip()
    webhook_path = os.getenv("WEBHOOK_PATH", "/webhook/sc").strip()
    webapp_host = os.getenv("WEBAPP_HOST", "0.0.0.0").strip()
    webapp_port_raw = (os.getenv("PORT") or os.getenv("WEBAPP_PORT") or "8080").strip()
    webhook_secret = os.getenv("WEBHOOK_SECRET", "").strip() or None
    download_dir = os.getenv("DOWNLOAD_DIR", "downloads").strip()

    if not bot_token:
        raise ValueError("BOT_TOKEN is missing in .env")
    if not webhook_url:
        raise ValueError("WEBHOOK_URL is missing in .env")

    try:
        webapp_port = int(webapp_port_raw)
    except ValueError as exc:
        raise ValueError("WEBAPP_PORT must be an integer") from exc

    return Config(
        bot_token=bot_token,
        webhook_url=webhook_url,
        webhook_path=webhook_path,
        webapp_host=webapp_host,
        webapp_port=webapp_port,
        webhook_secret=webhook_secret,
        download_dir=download_dir,
    )
