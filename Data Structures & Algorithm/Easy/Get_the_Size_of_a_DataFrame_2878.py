import pandas as pd

def getDataframeSize(players: pd.DataFrame) -> List[int]:

    rows = len(players)
    cols = len(players.columns)

    return [rows, cols]
