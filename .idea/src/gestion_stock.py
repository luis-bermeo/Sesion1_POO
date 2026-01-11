# Definición de la clase
class Producto:

    def __init__(self, referencia, nombre, precio, stock):
        self.referencia = referencia
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def vender(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
            print(f"Venta realizada. Stock restante: {self.stock}")
        else:
            print(f"[ERROR] Stock insuficiente para la referencia {self.referencia}")

    def reponer(self, cantidad):
        self.stock += cantidad
        print(f"Stock actualizado: {self.stock}")


# MAIN (código de prueba)
if __name__ == "__main__":
    raton = Producto("R001", "Ratón", 15.99, 10)
    teclado = Producto("T001", "Teclado", 25.99, 5)

    raton.vender(3)     # venta correcta
    raton.vender(20)    # venta fallida
    teclado.reponer(5)  # reposicion
