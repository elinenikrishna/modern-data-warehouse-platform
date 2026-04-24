import logging
from src.config.settings import LOG_DIR
def get_logger(name: str = "warehouse_pipeline") -> logging.Logger:
    LOG_DIR.mkdir(exist_ok=True)
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        fh = logging.FileHandler(LOG_DIR / "pipeline_run.log")
        fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
        fh.setFormatter(fmt); logger.addHandler(fh)
        ch = logging.StreamHandler(); ch.setFormatter(fmt); logger.addHandler(ch)
    return logger
