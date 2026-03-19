import pandas as pd
from importlib.resources import files


def _load() -> pd.DataFrame:
    data_path = files("re_profiles.data").joinpath("re_data.csv")
    return pd.read_csv(data_path, index_col="snapshot")


def wind() -> pd.DataFrame:
    """Return hourly wind capacity factor profiles as a DataFrame.

    Returns
    -------
    pd.DataFrame
        DataFrame with index 'snapshot' (0–8759) and column 'wind'.
    """
    return _load()[["wind"]]


def solar() -> pd.Series:
    """Return hourly solar capacity factor profiles as a Series.

    Returns
    -------
    pd.Series
        Series with index 'snapshot' (0–8759) and name 'solar'.
    """
    return _load()["solar"]
