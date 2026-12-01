import pandas as pd

# Ler o arquivo CSV
df = pd.read_csv("RAFAELLI SAVITTI DA COSTA SILVA - Automobile_data.csv")

# Remover dados duplicados e vazios
df = df.drop_duplicates()
df = df.dropna()

# Salvar uma nova planilha limpa
df.to_csv("Automobile_data_limpo.csv", index=False)

print(df)