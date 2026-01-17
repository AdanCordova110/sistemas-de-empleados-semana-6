# ===============================
# Aplicación de Conceptos de POO
# Lenguaje: Python
# Autor: Paul
# ===============================

# Clase base
class Empleado:
    def __init__(self, nombre, salario):
        # Encapsulación: atributo privado
        self.nombre = nombre
        self.__salario = salario

    # Método getter para acceder al salario (encapsulación)
    def get_salario(self):
        return self.__salario

    # Método setter para modificar el salario
    def set_salario(self, nuevo_salario):
        if nuevo_salario > 0:
            self.__salario = nuevo_salario
        else:
            print("El salario debe ser positivo")

    # Método que será sobrescrito (polimorfismo)
    def calcular_salario(self):
        return self.__salario

    def mostrar_info(self):
        print(f"Empleado: {self.nombre}, Salario: ${self.__salario}")


# Clase derivada (Herencia)
class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, nombre, salario, bono):
        super().__init__(nombre, salario)
        self.bono = bono

    # Polimorfismo: sobrescritura del método
    def calcular_salario(self):
        return self.get_salario() + self.bono

    def mostrar_info(self):
        print(f"Empleado Tiempo Completo: {self.nombre}, Salario Total: ${self.calcular_salario()}")


# Programa principal
if __name__ == "__main__":
    # Creación de objetos (instancias)
    empleado1 = Empleado("Carlos", 500)
    empleado2 = EmpleadoTiempoCompleto("Ana", 800, 200)

    # Uso de métodos
    empleado1.mostrar_info()
    print("Salario calculado:", empleado1.calcular_salario())

    print("---------------------------")

    empleado2.mostrar_info()
    print("Salario calculado:", empleado2.calcular_salario())
