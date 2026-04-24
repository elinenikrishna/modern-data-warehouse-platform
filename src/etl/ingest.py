import pandas as pd
from src.config.settings import SOURCE_FILES
from src.utils.logger import get_logger
logger = get_logger(__name__)
def read_source(name: str) -> pd.DataFrame:
    path = SOURCE_FILES[name]
    if not path.exists(): raise FileNotFoundError(f"Missing source file: {path}")
    logger.info("Reading source file: %s", path)
    return pd.read_csv(path)
def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [c.strip().lower() for c in df.columns]
    return df
