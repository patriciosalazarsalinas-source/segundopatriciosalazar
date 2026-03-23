class EquipoConstruccion:
    def __init__(self, nombre, codigo, peso):
        self.nombre = nombre
        self.codigo = codigo
        self.peso = peso
        self.estado = "Inactivo"

    def activar(self):
        self.estado = "Activo"
        print(f"--- {self.nombre} Activado ---")

    def detener(self):
        self.estado = "Inactivo"
        print(f"--- {self.nombre} Detenido ---")

    def mostrarInformacion(self):
        print(f"Equipo: {self.nombre}")
        print(f"Código: {self.codigo}")
        print(f"Peso: {self.peso} kg")
        print(f"Estado: {self.estado}")