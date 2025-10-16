from pathlib import Path
import pandas as pd

directory = Path("CSVs")
files = list(directory.glob("*.csv"))
columnId = "ID_Jogo"

print(f"Files in {directory}: ", files)

dataframes = [pd.read_csv(uri) for uri in files]
print("Files:", len(dataframes))

dataframesConcat = pd.concat(dataframes, ignore_index=True)
finalDataframe = dataframesConcat.drop_duplicates(subset=[columnId], keep="first")
finalDataframe.to_excel(f"{directory}/finalDataframe.xlsx", index=False)