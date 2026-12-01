import pandas as pd

df = pd.read_csv("RAFAELLI SAVITTI DA COSTA SILVA - Automobile_data.csv")

# Encontrar o carro mais caro
carro_mais_caro = df.loc[df["price"].idxmax()]

print(carro_mais_caro)