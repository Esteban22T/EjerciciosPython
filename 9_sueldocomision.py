sueldobase = float(input("Ingrese el sueldo base: "))

venta1 = float(input("Ingrese el valor de la primera venta: "))
venta2 = float(input("Ingrese el valor de la segunda venta: "))
venta3 = float(input("Ingrese el valor de la tercera venta: "))

comisiones = (venta1 + venta2 + venta3) * 0.10
totalsueldo = sueldobase + comisiones

print("Total en comisiones:", comisiones)
print("Total a recibir en el mes:", totalsueldo)