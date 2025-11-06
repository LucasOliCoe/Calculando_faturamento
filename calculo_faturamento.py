#Preparando o ambiente
import pandas as pd

#Leitura dos dados csv
df = pd.read_csv("C:\\Users\\lucas\\Downloads\\vendas_ficticias.csv")

#Confere o dataframe
df.head()

#Cria a coluna faturamento
df["faturamento"] = df["quantidade"] * df["preco_unitario"]

#Confere a coluna nova
df.head()

#Salva o dataframe em um arquivo csv
df.to_csv("df_faturamento.csv", sep=";", index=False, decimal=",")

#Soma por produto
resultado = (
    df.groupby("produto", as_index=False)["faturamento"]           #Cria grupos por produto
    .sum()                                                         #Soma a coluna dentro de cada grupo
    .rename(columns={"faturamento": "faturamento_total"})          #Deixa o nome da coluna final mais claro
    .sort_values("faturamento_total", ascending=False)             #Ordena do maior para o menor faturamento
)

resultado.head(10)

#Salva o dataframe em um arquivo csv
resultado.to_csv("faturamento_por_produto.csv", sep=";", index=False, decimal=",")

#Lista os 5 produtos com maior faturamento
top5 = resultado.nlargest(5, "faturamento_total")
top5

#Calcula o ticket médio por produto
tkt = (
    df.groupby("produto", as_index=False)
      .agg(
          faturamento_total=("faturamento", "sum"),
          quantidade_total=("quantidade", "sum")            #Agrupa por produto e soma faturamento + quantidade
      )
)
tkt["ticket_medio"] = tkt["faturamento_total"] / tkt["quantidade_total"]          #Cria o ticket médio
tkt.sort_values("ticket_medio", ascending=False).head(10)                         #Ordena primeiro pelos produtos que mais faturaram

#Salva o dataframe em um arquivo csv
tkt.to_csv("ticket_medio_por_produto.csv", sep=";", index=False, decimal=",")