import collections.abc
if not hasattr(collections, 'Mapping'):
    collections.Mapping = collections.abc.Mapping

from experta import Rule, Fact, KnowledgeEngine, AND, OR, NOT

# DEFINIMOS LO HECHOS
class Clima(Fact):
    """Info about the weather."""
    pass

class HumedadSuelo(Fact):
    """Info about the soil moisture."""
    pass

class EstadoPlantas(Fact):
    """Info about the plants health."""
    pass

class Alerta(Fact):
    """Alert system for extreme conditions."""
    pass


# DEFINIMOS EL MOTOR DE CONOCIMIENTO
class SistemaRiego(KnowledgeEngine):
    @Rule(OR(AND(Clima(tipo='soleado'), HumedadSuelo(nivel='bajo')), AND(Clima(tipo='nublado'), HumedadSuelo(nivel='bajo'))))
    def regar_plantas(self):
        print("Acción: Regar las plantas.")
        self.retract(self.fact_humedad) # Borra el hecho fact_humedad: ver cargar_datos_iniciales(self) (evita dos hechos del mismo tipo)
        self.fact_humedad = self.declare(HumedadSuelo(nivel='alto')) # se crea el nuevo hecho fact_humedad
        print("Nuevo estado: Humedad del suelo alta.")

    @Rule(AND(HumedadSuelo(nivel='alto'), NOT(EstadoPlantas(estado='saludable'))))
    def aplicar_fertilizante(self):
        print("Acción: Aplicar fertilizante.")
        self.declare(EstadoPlantas(estado='saludable'))
        print("Nuevo estado: Plantas saludables.")

    @Rule(AND(Clima(tipo='lluvioso'), HumedadSuelo(nivel='alto')))
    def emitir_alerta(self):
        print("Acción: Emitir alerta de riesgo de inundación.")
        self.declare(Alerta(tipo='inundación'))
        print("Alerta: Riesgo de inundación activada.")

    def __init__(self):
        super().__init__()
        self.fact_humedad = None

    # Esto es para un inicio automatico de hechos
    def cargar_datos_iniciales(self):
        self.declare(Clima(tipo='soleado'))
        self.fact_humedad = self.declare(HumedadSuelo(nivel='bajo'))
        self.declare(EstadoPlantas(estado='no saludable'))

# INICIALIZAMOS EL ASISTENTE
engine = SistemaRiego()
engine.reset()
engine.cargar_datos_iniciales()
engine.run()