import pandas as pd
import matplotlib.pyplot as plt

# Trabalho com dados estatísticos
tabela_df = pd.read_excel("dados.xlsx")

# Trabalho com dados estatísticos
visualizacao = tabela_df[['Nome', 'Cargo']]
print(visualizacao)
print('-' * 50)
print(tabela_df['Salário'].describe())

# Gráfico de salários
plt.plot(tabela_df['Salário'])
plt.title("Distribuição dos Salários")
plt.xlabel("Funcionários (índice)")
plt.ylabel("Salário")
plt.show()