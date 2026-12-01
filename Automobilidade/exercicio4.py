import pandas as pd

df = pd.read_csv("RAFAELLI SAVITTI DA COSTA SILVA - Automobile_data.csv")

# Filtrar os carros da Toyota
toyota = df[df["company"].str.lower() == "toyota"]

print(toyota)