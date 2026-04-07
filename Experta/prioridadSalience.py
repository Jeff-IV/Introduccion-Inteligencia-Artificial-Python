import collections.abc
if not hasattr(collections, 'Mapping'):
    collections.Mapping = collections.abc.Mapping

from experta import Fact, Rule, KnowledgeEngine

# DEFINIMOS LOS HECHOS
class Computadora(Fact):
    """Estado de una computadora."""
    pass

# DEFINIMOS EL MOTOR DE CONOCIMIENTO
class SoporteComputadora(KnowledgeEngine):
    @Rule(Computadora(estado="no_responde"), salience=1)
    def reiniciar_computadora(self):
        print("Reiniciando la computadora.")
        self.declare(Computadora(estado="funcionando"))

    # Esta regla se incluye a proposito para mostrar el funcionamiento de salience
    @Rule(Computadora(estado="no_responde"), salience=2)
    def reiniciar_computadora2(self):
        print("Reiniciando la computadora2.")
    
    @Rule(Computadora(estado="funcionando"), salience=3)
    def computadora_ok(self):
        print("La computadora está funcionando correctamente.")

# EJECUTAMOS EL ASISTENTE
engine = SoporteComputadora()
engine.reset()
engine.declare(Computadora(estado="no_responde"))
engine.run()