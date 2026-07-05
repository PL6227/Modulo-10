import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('C:/Users/lukas/Downloads/ecommerce_preparados.csv')
print(df.head())
print(df.shape)
print(df.info())
print(df[['Nota', 'N_Avaliações', 'Desconto', 'Preço']].describe())

contagem_genero = df['Gênero'].value_counts()
print(contagem_genero)
top_generos = contagem_genero.head(6)
print(top_generos)
contagem_temporada = df['Temporada'].value_counts()
top_temporadas = contagem_temporada.head(4)
print(top_temporadas)

# GRAFICO 1 - GRAFICO DE DISPERSAO (Preço x Nota)
plt.figure(figsize=(8, 5))
plt.scatter(df['Preço'], df['Nota'], color='blue', alpha=0.5)
plt.title('Grafico de Dispersao - Preço x Nota')
plt.xlabel('Preço (R$)')
plt.ylabel('Nota do produto')

# GRAFICO 2 - MAPA DE CALOR (correlacao entre colunas numericas)
colunas_numericas = df[['Nota', 'N_Avaliações', 'Desconto', 'Preço']]
correlacao = colunas_numericas.corr()
plt.figure(figsize=(6, 5))
sns.heatmap(correlacao, annot=True, cmap='coolwarm')
plt.title('Mapa de Calor - Correlacao entre as colunas')

# GRAFICO 3 - GRAFICO DE BARRA (quantidade de produtos por genero)
plt.figure(figsize=(8, 5))
plt.bar(top_generos.index, top_generos.values, color='green')
plt.title('Quantidade de Produtos por Genero')
plt.xlabel('Genero')
plt.ylabel('Quantidade de produtos')
plt.xticks(rotation=45)

# GRAFICO 4 - GRAFICO DE PIZZA (proporcao de produtos por temporada)
plt.figure(figsize=(6, 6))
plt.pie(top_temporadas.values, labels=top_temporadas.index, autopct='%1.1f%%')
plt.title('Proporcao de Produtos por Temporada')

# GRAFICO 5 - GRAFICO DE DENSIDADE (distribuicao do preço)
plt.figure(figsize=(8, 5))
df['Preço'].plot(kind='density', color='purple')
plt.title('Grafico de Densidade - Distribuicao do Preço')
plt.xlabel('Preço (R$)')
plt.ylabel('Densidade')

plt.show()