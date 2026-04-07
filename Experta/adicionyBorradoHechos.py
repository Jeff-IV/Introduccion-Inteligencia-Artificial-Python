import collections.abc
if not hasattr(collections, 'Mapping'):
    collections.Mapping = collections.abc.Mapping

from experta import Fact, Rule, KnowledgeEngine, AND, OR, NOT

# DEFINIMOS LOS HECHOS
class ProblemaComputador(Fact):
    """Hecho que representa un síntoma o condición"""
    pass

# DEFINIMOS EL MOTOR DE CONOCIMIENTO
class DiagnosticoComputador(KnowledgeEngine):

    @Rule(ProblemaComputador(sintoma="no_enciende"))
    def sin_energia(self):
        print("🔌 Posible problema de energía.")
        self.declare(ProblemaComputador(sintoma="verificar cable de poder"))

    @Rule(ProblemaComputador(sintoma="verificar cable de poder"))
    def verificar_energia(self):
        print("✅ Verifique si el cable está conectado correctamente.")
        #eliminamos este hecho para no repetir la evaluación
        for fact in self.facts.values():
            if isinstance(fact, ProblemaComputador) and fact["sintoma"] == "verificar cable de poder":
                self.retract(fact)
            
    @Rule(ProblemaComputador(sintoma='enciende pero no arranca sistema'))
    def posible_problema_software(self):
        print("💾 Posible problema de software.")
        self.declare(ProblemaComputador(sintoma='verificar sistema operativo'))

    @Rule(ProblemaComputador(sintoma='verificar sistema operativo'))
    def verificar_software(self):
        print("📀 Revise si el sistema operativo está dañado.")
        for fact in self.facts.values():
            if isinstance(fact, ProblemaComputador) and fact['sintoma'] == 'verificar sistema operativo':
                self.retract(fact)

    @Rule(ProblemaComputador(sintoma='pantalla azul'))
    def problema_hardware(self):
        print("🖥️ Posible fallo de hardware.")
        self.declare(ProblemaComputador(sintoma='revisar RAM'))

#INICIALIZAMOS EL SISTEMA DE DIAGNOSTICO
engine = DiagnosticoComputador()
#LO PREPARAMOS APRA RECIBIR HECHOS
engine.reset()
#ENTREGAMOS LOS HECHOS
engine.declare(ProblemaComputador(sintoma="no enciende"))
engine.declare(ProblemaComputador(sintoma="enciende pero no arranca sistema"))
engine.declare(ProblemaComputador(sistema="pantalla azul"))
#CORREMOS EL PROGRAMA
engine.run()