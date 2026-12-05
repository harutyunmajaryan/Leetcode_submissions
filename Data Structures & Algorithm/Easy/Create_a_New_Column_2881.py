import pandas as pd

def createBonusColumn(employees: pd.DataFrame) -> pd.DataFrame:
    df = employees.copy()
    df["bonus"] = employees["salary"] * 2
    return df
