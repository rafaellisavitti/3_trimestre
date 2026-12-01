import pandas as pd

df = pd.read_csv("RAFAELLI SAVITTI DA COSTA SILVA - Automobile_data.csv")

# Contar carros por empresa
total_carros = df["company"].value_counts()

print(total_carros)