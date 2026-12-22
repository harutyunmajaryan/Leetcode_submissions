import pandas as pd

def modifySalaryColumn(employees: pd.DataFrame) -> pd.DataFrame:

 """
 The column called salary becomes a column with doubled values.
 """
 
    employees["salary"] = employees["salary"] * 2
    return employees
