import pandas as pd

print ('Listas do python x Séries do Pandas')


produtos = ['Notebook','Smartphone','Tablet', 'Smartchwatch','Câmera']
quantidade_estoque = [15,30,20,10,25,]
print(produtos)
print(quantidade_estoque)

#séries
series = pd.Series(quantidade_estoque)
print(series)

series = pd.Series(produtos)
print(series)

# indice personalizados

estoque = pd.Series(quantidade_estoque, index=produtos )

print(estoque)

#tipos
print(type(series))
print(type(quantidade_estoque))
