#A partir do conjunto de dados fornecido, imprima as cinco últimas linhas.  cv 

import io
import pandas as pd

# Ler o ficheiro CSV diretamente
df = pd.read_csv('RAFAELLI SAVITTI DA COSTA SILVA - Automobile_data.csv')

# Imprimir as últimas 5 linhas sem o índice
print(df.tail(5).to_string(index=False))          
                                                                               

                                                                               