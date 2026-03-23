
from CLASES.Claseexcavadora.Excavadora import Excavadora
from CLASES.Clasegrua.Grua import Grua

exca = Excavadora("Excavadora", "EC001", 18000, 1.5)
grua = Grua("Grúa Torre", "EC002", 12000, 60)

exca.activar()
exca.mostrarInformacion()
exca.excavar()

print("-" * 25)

grua.activar()
grua.mostrarInformacion()
grua.levantarCarga()