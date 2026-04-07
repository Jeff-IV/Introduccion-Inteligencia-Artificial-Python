import collections.abc
if not hasattr(collections, 'Mapping'):
    collections.Mapping = collections.abc.Mapping

from experta import Fact, Rule, KnowledgeEngine

#DEFINIR HECHOS
class Symptom(Fact):
    """Representa un síntoma observado."""
    pass   

#DEFINIR EL MOTOR DE INFERENCIA
class MedicalDiagnosisEngine(KnowledgeEngine):
    
    @Rule(Symptom(name="fiebre"),Symptom(name="tos"), Symptom(name="dolor_cuerpo"))
    def dianose_gripe(self):
        print("Diagnostico: Posible gripe. Recomendacíon: Consultar al médico.")


#CREAR Y EJECUTAR EL MOTOR
engine = MedicalDiagnosisEngine()
engine.reset() #PREPARA EL MOTOR PARA RECIBIR HECHOS.
engine.declare(Symptom(name="fiebre"),Symptom(name="tos"), Symptom(name="dolor_cuerpo"))
engine.run() #EJECUTA LAS REGLAS