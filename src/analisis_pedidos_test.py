from analisis_pedidos import *

print("Leyendo datos de pedidos de 'data/amazon.csv'...")
PEDIDOS = lee_amazon_data('data/amazon.csv')

def test_obtiene_paises_unicos():    
    print("Probando obten_paises...")
    paises = obten_paises(PEDIDOS)
    assert paises == {'India', 'Canada', 'United States', 'Australia', 'United Kingdom'}

def test_busca_pedido_con_mayor_total():
    print("Probando busca_pedido_con_mayor_total...")
    pedido_max_us = busca_pedido_con_mayor_total(PEDIDOS, 'United States')    
    assert pedido_max_us.total_amount == 3521.85
    assert pedido_max_us.customer_name == 'Vivaan Joshi'

    pedido_max_uk = busca_pedido_con_mayor_total(PEDIDOS, 'United Kingdom')    
    assert pedido_max_uk.total_amount == 3513.65
    assert pedido_max_uk.customer_name == 'Pooja Patel'

    assert busca_pedido_con_mayor_total(PEDIDOS, 'Nonexistent Country') == None

def test_busca_ultimos_pedidos_de_usuario():
    print("Probando busca_ultimos_pedidos_de_usuario...")
    ultimos_pedidos = busca_ultimos_pedidos_de_usuario(PEDIDOS, 'Aarav Sharma')    
    assert len(ultimos_pedidos) == 5
    assert ultimos_pedidos[0].order_date == date(2024, 12, 15)
    assert ultimos_pedidos[-1].order_date == date(2024, 12, 28)

def test_calcula_suma_gastos_envio_de_usuario():
    print("Probando calcula_suma_gastos_envio_de_usuario...")
    suma_gastos = calcula_suma_gastos_envio_de_usuario(PEDIDOS, 'Aarav Sharma')    
    assert abs(suma_gastos - 3831.81) < 1e-6

def test_calcula_suma_gastos_envio_de_usuario_2():
    print("Probando calcula_suma_gastos_envio_de_usuario...")
    suma_gastos = calcula_suma_gastos_envio_de_usuario_2(PEDIDOS, 'Aarav Sharma')    
    assert abs(suma_gastos - 3831.81) < 1e-6

def test_estan_todos_entregados():
    print("Probando estan_todos_entregados...")
    assert estan_todos_entregados(PEDIDOS, 'Aarav Sharma') == False
    ultimos = busca_ultimos_pedidos_de_usuario(PEDIDOS, 'Aarav Sharma')
    assert estan_todos_entregados(ultimos, 'Aarav Sharma') == True
    assert estan_todos_entregados(PEDIDOS, 'Nonexistent User') == True  # Vacío

def test_busca_usuario_mayor_total():
    print("Probando busca_usuario_mayor_total...")
    usuario, total = busca_usuario_mayor_total(PEDIDOS)
    assert usuario == 'Pooja Kapoor'
    assert abs(total - 547832.64) < 1e-2
    assert busca_usuario_mayor_total([]) == None

def test_calcula_categorías_top_por_pais():
    print("Probando calcula_categorías_top_por_pais...")
    categorias_top = calcula_categorías_top_por_pais(PEDIDOS, top_n=2)
    categorias_top_expected = {
        'India': ['Sports & Outdoors', 'Electronics'], 
        'United States': ['Books', 'Electronics'], 
        'Canada': ['Home & Kitchen', 'Sports & Outdoors'], 
        'Australia': ['Books', 'Electronics'], 
        'United Kingdom': ['Electronics', 'Home & Kitchen']}
    assert categorias_top == categorias_top_expected

test_obtiene_paises_unicos()
#test_busca_pedido_con_mayor_total()
#test_busca_ultimos_pedidos_de_usuario()
#test_calcula_suma_gastos_envio_de_usuario()
#test_calcula_suma_gastos_envio_de_usuario_2()
#test_estan_todos_entregados()
#test_busca_usuario_mayor_total()
#test_calcula_categorías_top_por_pais()
print("Todos los tests se ejecutaron correctamente.")