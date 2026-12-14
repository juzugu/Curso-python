def calcular_iva(total):
    return total * 0.19

total_pedido = 50000
iva = calcular_iva(total_pedido)
print(f"IVA a pagar: {iva}")