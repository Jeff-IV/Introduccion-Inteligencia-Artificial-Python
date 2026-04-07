import collections.abc
if not hasattr(collections, 'Mapping'):
    collections.Mapping = collections.abc.Mapping

from experta import Fact, Rule, KnowledgeEngine, AND, OR, NOT

# DEFINIMOS LOS HECHOS
class Planta(Fact):
    """Información sobre la planta."""
    pass

class Ambiente(Fact):
    """Las condiciones ambientales que afectan la planta."""
    pass


# CREAMOS EL MOTOR DE CONOCIMIENTO
class AsistenteCuidadoPlantas(KnowledgeEngine):
    @Rule(AND(Planta(tipo="tomate", nivel_agua="bajo"), Ambiente(sol="alto", humedad="media")))
    def cuidado_tomate(self):
        print("Riega la planta de tomate más frecuentemente y revisala por quemaduras de sol.")

    @Rule(OR(Planta(tipo="pepino", nivel_agua="alto"), Ambiente(humedad="alta")))
    def cuidado_pepino(self):
        print("Reduce el riego del pepino y asegura una buena circulación de aire.")

    @Rule(AND(Planta(tipo="lechuga"), NOT(Planta(tipo="lechuga", salud="buena"))))
    def cuidado_lechuga(self):
        print("Revisa la lechuga por plagas y enfermedades, considera usar pesticidas naturales.")

    @Rule(AND(Planta(tipo="zanahoria", etapa_crecimiento="plántula"), OR(Ambiente(temperatura="fria"), Ambiente(humedad="baja")) , NOT(Ambiente(lluvia="reciente"))))
    def cuidado_zanahoria(self):
        print("Protege las plántulas de zanahoria del frío y mantenga la humedad del suelo sin excesos de riego.")


engine = AsistenteCuidadoPlantas()
engine.reset()
engine.declare(Planta(tipo="tomate", nivel_agua="bajo"))
engine.declare(Ambiente(sol='alto', humedad='media'))
engine.declare(Planta(tipo='pepino', nivel_agua='alto'))
engine.declare(Ambiente(humedad='alta'))
engine.declare(Planta(tipo='lechuga', salud='pobre'))
engine.declare(Planta(tipo='zanahoria', etapa_crecimiento='plántula'))
engine.declare(Ambiente(temperatura='fría', humedad='baja', lluvia='ninguna'))
engine.run()