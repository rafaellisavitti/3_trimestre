import pandas as pd

df = pd.read_csv("RAFAELLI SAVITTI DA COSTA SILVA - Automobile_data.csv")

# Ordenar pelo preço
ordenados = df.sort_values(by="price")

print(ordenados)