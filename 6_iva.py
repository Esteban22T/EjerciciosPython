valorcompra = input("Ingrese el valor de la compra para hacer los cálculos: ")

descuento = valorcompra * 0.10
subtotal = valorcompra - descuento
iva = subtotal * 0.19
total = subtotal + iva

print("Valor de la compra:", valorcompra)
print("Descuento (10%):", descuento)
print("IVA (19%):", iva)
print("Total a pagar:", total)