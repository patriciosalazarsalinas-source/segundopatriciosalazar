from Equipoconstruccion.Equipoconstruccion import EquipoConstruccion

class Grua(EquipoConstruccion):
    def __init__(self, nombre, codigo, peso, alturaMaxima):
        super().__init__(nombre, codigo, peso)
        self.alturaMaxima = alturaMaxima

    def levantarCarga(self):
        print("La grúa está levantando carga")

    def mostrarInformacion(self):
        super().mostrarInformacion()
        print(f"Altura máxima: {self.alturaMaxima} m")
        