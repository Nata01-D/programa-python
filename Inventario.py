
#MATRIZ DE INVENTARIO
inventario=[
     ["A1001", "Shampoo", 7,10],
     ["A1002", "Acondicionador", 12,10],
     ["A1003", "Cepillo", 9,12],
     ["A1004", "Texturizante", 8,14],
     ["A1005", "Exfoliante",  8,8],
  ]
    
#FUNCION
def calcular_pedido(stock_actual,stock_minimo):
     if stock_actual<stock_minimo:
       cantidad=stock_minimo-stock_actual
       
     else:cantidad = 0 
     return cantidad

#RECORRER LA MATRIZ
for articulo in inventario:
     nombre = articulo[1]
     stock_actual = articulo[2]
     stock_minimo = articulo[3]

     pedido = calcular_pedido(stock_actual,stock_minimo)

     print(nombre, "-> Pedir:", pedido, "unidades")
    
