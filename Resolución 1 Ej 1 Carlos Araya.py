# Caso 1 Tienda Vintage
# Calculador de Precios
# Creado por Carlos Araya

montoCompra = 0
montoArticulo = 0
cantidadArticulos = 0
descuento = 0
categoria = ""

montoArticulo = int(input("Ingrese valor del articulo: "))
cantidadArticulos = int(input("Ingrese cantidad de articulos: "))
montoCompra = montoArticulo * cantidadArticulos
categoria = input("Ingrese la categoria a la cual pertenece el articulo:")

if categoria == "Bisuteria":
    descuento = montoCompra * 0.20
elif categoria == "Calzado":
    descuento = montoCompra * 0.35
elif categoria == "Lenceria":
    descuento = montoCompra * 0.10
elif categoria == "Abrigos":
    descuento = montoCompra * 0.50
else: print("Categoria invalida por favor ingrese categoria correcta")

montoCompra = montoCompra - descuento

IVA = montoCompra * 0.13
montoCompra += IVA

print("Se compran", cantidadArticulos, "articulos de", categoria, "de valor", montoArticulo,
      "para un total de", montoCompra)
