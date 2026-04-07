import collections.abc
if not hasattr(collections, 'Mapping'):
    collections.Mapping = collections.abc.Mapping

from experta import Fact, KnowledgeEngine, Rule, DefFacts, AND, OR, NOT

# DEFINICION DE LOS HECHOS
class Sintoma(Fact):
    """Hecho que representa un síntoma reportado."""
    pass

class Diagnostico(Fact):
    """Hecho para marcar que ya se hizo un diagnóstico (lock-fact)."""
    pass

# DEFINICIÓN DEL MOTOR DE CONOCIMIENTO
class DiagnosticoComputadora(KnowledgeEngine):
    # "@DefFacts" es un decorador que se usa para definir los hechos iniciales
    # que se cargan automáticamente en el motor cuando se llama al método reset().
    @DefFacts()
    def hechos_iniciales(self):
        yield Fact(inicio=True)

    @Rule(Fact(inicio=True), salience= 11)
    def bienvenida(self):
        print("Sistema experto de diagnóstico de computadoras iniciado. \n")

    #Regla con alta prioridad (salience)
    @Rule(Sintoma(nombre="no enciende"), salience=10)
    def diagnostico_fuente(self):
        print("Diagnóstico: Revisar la fuente de poder.")
        self.declare(Diagnostico(nombre="fuente de poder"))

    #Regla con prioridad media y sin loop
    @Rule(Sintoma(nombre="pantalla azul"), NOT(Diagnostico(nombre="RAM")), salience=5)
    def diagnostico_ram(self):
        print("Diagnóstico: Posible fallo en la memoria RAM.")
        self.declare(Diagnostico(nombre="RAM"))

    #Regla que no debe repetirse si ya se disparó
    @Rule(Sintoma(nombre="ruidos extraños"), NOT(Diagnostico(nombre="ventilador")), salience=5)
    def diagnostico_ventilador(self):
        print("Diagnóstico: Posible problema con el ventilador o el disco duro.")
        self.declare(Diagnostico(nombre="ventilador"))
    
    # Reglas con mismo salience (conflicto: resolución LIFO)
    @Rule(Sintoma(nombre="lento"), salience=1)
    def diagnostico_virus(self):
        print("Diagnóstico: Puede tener un virus.")

    @Rule(Sintoma(nombre="lento"), salience=1)
    def diagnostico_pocos_recursos(self):
        print("Diagnóstico: Pocos recursos disponibles (RAM/CPU).")


#INCIALIZAMOS EL DIAGNOSTICO
engine = DiagnosticoComputadora()
#PREPARAMOS EL MOTOR PARA RECIBIR HECHOS
engine.reset()
# Declarar síntomas del usuario (HECHOS)
engine.declare(Sintoma(nombre="pantalla azul"))
engine.declare(Sintoma(nombre="lento"))
engine.declare(Sintoma(nombre="ruidos extraños"))

# Ejecutar el motor de inferencia
engine.run()