import pandas as pd

# Dateipfad zur Excel-Datei angeben
excel_datei = "example.xlsx"

# Excel-Datei einlesen
dataframe = pd.re .read_excel(excel_datei)

dataframe.to_excel("example-out.xlsx")
# DataFrame anzeigen
print(dataframe)
