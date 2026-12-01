import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Carregar o ficheiro CSV
df = pd.read_csv('divulgacao redes sociais e podcast(in).csv')

# Criar um gráfico de dispersão (scatter plot)
sns.scatterplot(data=df, x='redes_sociais', y='monetizacao')

# Adicionar título ao gráfico
plt.title('Relação entre Redes Sociais e Monetização')

# Exibir o gráfico na tela
plt.show()  