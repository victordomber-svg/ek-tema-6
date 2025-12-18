from collections import defaultdict, Counter, namedtuple
import pandas as pd
from datetime import date

Pedido = namedtuple('Pedido', 
                    ['order_date',      # Fecha del pedido, de tipo date
                     'customer_name',   # Nombre del cliente, de tipo str
                     'product_name',    # Nombre del producto, de tipo str
                     'category',        # Categoría del producto, de tipo str                   
                     'shipping_cost',   # Gastos de envío, de tipo float
                     'total_amount',    # Importe total del pedido, de tipo float                   
                     'order_status',    # Estado del pedido, de tipo str
                     'country'          # País del cliente, de tipo str
                    ]) 

def lee_amazon_data_dataframe(ruta_csv: str) -> pd.DataFrame:
    """
    Lee los datos de Amazon desde un archivo CSV y devuelve un DataFrame de pandas.
    """
    amazon_df = pd.read_csv('data/amazon.csv', parse_dates=['OrderDate'])
    # Borramos algunas columnas que no nos interesan
    amazon_df.drop(columns=['OrderID', 'CustomerID', 'ProductID', 'City', 'State', 'SellerID', 'PaymentMethod', 'Brand', 'Quantity', 'UnitPrice', 'Discount', 'Tax'], inplace=True)
    return amazon_df

def lee_amazon_data(ruta_csv: str) -> list[Pedido]:
    """
    Lee los datos de Amazon desde un archivo CSV y devuelve una lista de tuplas
    representando cada pedido.
    """
    amazon_df = lee_amazon_data_dataframe(ruta_csv)
    pedidos = [Pedido(row.OrderDate.date(),
                    row.CustomerName,
                    row.ProductName, 
                    row.Category,                   
                    row.ShippingCost,
                    row.TotalAmount,                    
                    row.OrderStatus,
                    row.Country) for index, row in amazon_df.iterrows()]
    return pedidos

def obten_paises(pedidos: list[Pedido]) -> set[str]:
    """
    Devuelve un conjunto con los países únicos de los pedidos.

    Parámetros:
    pedidos (list[Pedido]): Lista de pedidos.

    Devuelve:
    set[str]: Conjunto de países únicos.
    """
    # TODO: Ejercicio 1
    pass

def busca_pedido_con_mayor_total(pedidos: list[Pedido], pais: str) -> Pedido | None:
    """
    Devuelve el pedido con el mayor total_amount. Si no hay pedidos en el país especificado, devuelve None.

    Parámetros:
    pedidos (list[Pedido]): Lista de pedidos.
    pais (str): País para filtrar los pedidos.

    Devuelve:
    Pedido | None: Pedido con el mayor total_amount en el país especificado, o None si no hay pedidos en ese país.
    """
    # TODO: Ejercicio 2
    pass

def busca_ultimos_pedidos_de_usuario(pedidos: list[Pedido], nombre_usuario: str) -> list[Pedido]:
    """
    Devuelve una lista con los últimos 5 pedidos de un usuario determinado, ordenados por fecha del pedido.

    Parámetros:
    pedidos (list[Pedido]): Lista de pedidos.
    nombre_usuario (str): Nombre del usuario.

    Devuelve:
    list[Pedido]: Lista con los últimos 5 pedidos del usuario.    
    """
    # TODO: Ejercicio 3
    pass

def calcula_suma_gastos_envio_de_usuario(pedidos: list[Pedido], nombre_usuario: str) -> float:
    """
    Calcula la suma total de los gastos de envío de un usuario determinado.
    Resuélvelo usando un generador.

    Parámetros:
    pedidos (list[Pedido]): Lista de pedidos.
    nombre_usuario (str): Nombre del usuario.

    Devuelve:
    float: Suma total de los gastos de envío del usuario.    
    """
    # TODO: Ejercicio 4
    pass

def calcula_suma_gastos_envio_de_usuario_2(pedidos: list[Pedido], nombre_usuario: str) -> float:
    """
    Calcula la suma total de los gastos de envío de un usuario determinado.
    Resuélvelo usando map y filter.
    
    Parámetros:
    pedidos (list[Pedido]): Lista de pedidos.
    nombre_usuario (str): Nombre del usuario.

    Devuelve:
    float: Suma total de los gastos de envío del usuario.
    """
    # TODO: Ejercicio 5
    pass

def estan_todos_entregados(pedidos: list[Pedido], nombre_usuario: str) -> bool:
    """
    Comprueba si todos los pedidos de un usuario determinado han sido entregados.
    Devuelve True si todos los pedidos están entregados, False en caso contrario.

    Parámetros:
    pedidos (list[Pedido]): Lista de pedidos.
    nombre_usuario (str): Nombre del usuario.

    Devuelve:
    bool: True si todos los pedidos están entregados, False en caso contrario.
    """
    # TODO: Ejercicio 6
    pass

def busca_usuario_mayor_total(pedidos: list[Pedido]) -> tuple[str, float] | None:
    """
    Busca el usuario con el mayor total_amount acumulado en todos sus pedidos.
    Devuelve el nombre del usuario y la cantidad total.
    Si no hay pedidos, devuelve None.

    Parámetros:
    pedidos (list[Pedido]): Lista de pedidos.

    Devuelve:
    tuple[str, float] | None: Nombre del usuario con el mayor total_amount acumulado y la cantidad total, o None si no hay pedidos.
    """
    # TODO: Ejercicio 7
    pass

def calcula_categorías_top_por_pais(pedidos: list[Pedido], top_n: int = 3) -> dict[str, list[str]]:
    """
    Calcula las categorías con más pedidos por país.
    Devuelve un diccionario con las top_n categorías con más pedidos por país, 
    ordenadas de mayor a menor número de pedidos.

    Parámetros:
    pedidos (list[Pedido]): Lista de pedidos.
    top_n (int): Número de categorías top a devolver por país.

    Devuelve:
    dict[str, list[str]]: Diccionario con las top_n categorías (ordenadas de mayor a menor número de pedidos) con más pedidos por país.    
    """
    # TODO: Ejercicio 8
    pass