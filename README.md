# FP1 - Teoría - Ejercicios del Tema 6

En estos ejercicios trabajaremos con un dataset de pedidos de Amazon (`data/amazon.csv`).

El módulo `analisis_pedidos.py` ya incluye la definición del tipo `Pedido` (`namedtuple`) y las funciones de lectura de datos (`lee_amazon_data` y `lee_amazon_data_dataframe`), por lo que no es necesario que las implementes.

Tu tarea consiste en implementar las siguientes funciones de análisis y verificar su correcto funcionamiento utilizando el archivo de pruebas `analisis_pedidos_test.py`. **Debes utilizar definiciones por comprensión (generadores) siempre que sea posible**.

## Ejercicio 1: Obtención de países únicos

Implementa la función `obten_paises`. Esta función recibe una lista de pedidos y debe devolver un conjunto (`set`) con los nombres de todos los países que aparecen en dicha lista.

## Ejercicio 2: Búsqueda del pedido con mayor importe por país

Implementa la función `busca_pedido_con_mayor_total`. La función recibe la lista de pedidos y el nombre de un país. Debe devolver el `Pedido` que tenga el campo `total_amount` más alto dentro de los pedidos de ese país.

* Si el país no existe en la lista de pedidos, la función debe devolver `None`.

**Haz uso de la función predefinida `max` para resolver este ejercicio.**

## Ejercicio 3: Últimos pedidos de un usuario

Implementa la función `busca_ultimos_pedidos_de_usuario`. Esta función recibe la lista de pedidos y el nombre de un usuario. Debe devolver una lista con los **5 últimos pedidos** realizados por ese usuario, ordenados cronológicamente por su fecha (`order_date`).

**Haz uso de la función predefinida `sorted` para resolver este ejercicio.**

## Ejercicio 4: Suma de gastos de envío (versión generador)

Implementa la función `calcula_suma_gastos_envio_de_usuario`. Debe calcular la suma total de los gastos de envío (`shipping_cost`) de un usuario específico.

**Haz uso de la función predefinida `sum` junto con un generador para resolver este ejercicio.**

## Ejercicio 5: Suma de gastos de envío (versión map/filter)

Implementa la función `calcula_suma_gastos_envio_de_usuario_2`. El objetivo es el mismo que en el ejercicio anterior: calcular la suma de los gastos de envío de un usuario.

**Haz uso de la función predefinida `sum` junto con `map` y `filter` para resolver este ejercicio.**

## Ejercicio 6: Verificación de entregas completas

Implementa la función `estan_todos_entregados`. Esta función debe devolver `True` si **todos** los pedidos realizados por un usuario concreto tienen el estado (`order_status`) igual a `'Delivered'`. En caso contrario, devolverá `False`.

**Haz uso de la función predefinida `all` para resolver este ejercicio.**

## Ejercicio 7: Usuario con mayor gasto total

Implementa la función `busca_usuario_mayor_total`. Esta función debe calcular el importe total acumulado (`total_amount`) de **todos** los pedidos para **cada usuario** y devolver una tupla con el nombre del usuario que ha gastado más y dicha cantidad total.

* Si la lista de pedidos está vacía, debe devolver `None`.
* Utiliza un diccionario (`dict` o `defaultdict`) para acumular los totales por usuario.
* Utiliza `max` para buscar el item con mayor acumulado del diccionario anterior.

Prueba la función mediante la función de test `test_busca_usuario_mayor_total` en `analisis_pedidos_test.py`.

## Ejercicio 8: Categorías top por país

Implementa la función `calcula_categorías_top_por_pais`. Esta función recibe la lista de pedidos y un número entero `top_n` (con valor por defecto 3).

La función debe devolver un diccionario donde:
* Las **claves** son los países.
* Los **valores** son listas con las `top_n` categorías de productos más vendidas (más frecuentes) en ese país, ordenadas de mayor a menor frecuencia.

Utiliza `Counter` para facilitar el conteo y la obtención de los elementos más comunes de cada país.
