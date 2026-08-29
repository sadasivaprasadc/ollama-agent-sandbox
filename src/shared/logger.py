import logging
from rich.logging import RichHandler
from src.shared.config import settings

def setup_logger(name: str = "ollama-agent-sandbox") -> logging.Logger:
    logging.basicConfig(
        level=settings.LOG_LEVEL,
        format="%(message)s",
        datefmt="[%X]",
        handlers=[RichHandler(rich_tracebacks=True, markup=True)]
    )
    return logging.getLogger(name)

logger = setup_logger()
