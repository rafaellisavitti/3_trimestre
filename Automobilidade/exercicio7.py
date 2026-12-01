import pandas as pd

df = pd.read_csv("RAFAELLI SAVITTI DA COSTA SILVA - Automobile_data.csv")

# Calcular a média por empresa
media = df.groupby("company")["average-mileage"].mean()

print(media)









