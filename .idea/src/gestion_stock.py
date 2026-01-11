# Definición de la clase
class Producto:

    def __init__(self, referencia, nombre, precio, stock):
        self.referencia = referencia
        self.nombre = nombre
        self.precio = precio
        self.stock = stock


# MAIN (código de prueba)
if __name__ == "__main__":
    raton = Producto("R001", "Ratón", 15.99, 10)
    teclado = Producto("T001", "Teclado", 25.99, 5)

    raton.vender(3)     # venta correcta
    raton.vender(20)    # venta fallida
    teclado.reponer(5)  # reposicion
