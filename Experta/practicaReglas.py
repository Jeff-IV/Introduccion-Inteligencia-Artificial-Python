import collections.abc
if not hasattr(collections, 'Mapping'):
    collections.Mapping = collections.abc.Mapping

from experta import Rule, Fact, KnowledgeEngine, AND, OR, NOT
#ESTRUCTURA BÁSICA DE UNA REGLA

class MiMotor(KnowledgeEngine):
    @Rule(Fact(algo="valor"))
    def mi_regla(self):
        print("Acción ejecutada porque la condición fue verdadera")
#Fact: Representa un hecho en la base de conocimientos.
#KnowledgeEngine: Es la clase base para crear un motor de reglas.


# OPERADOR AND EN LAS REGLAS (esta regla viene por defecto)
class AsistenteCultivo(KnowledgeEngine):

    @Rule(AND(Fact(planta="rosal"), Fact(edad_dias=30), Fact(estado_suelo="seco")))
    def trasplantar_rosal(self):
        print("Trasplantar el rosal debido a que tiene 30 días y el suelo está seco.")

# OPERADOR OR EN LAS REGLAS (no olvidar la importación)
class AsistenteCultivo(KnowledgeEngine):

    @Rule(OR(Fact(planta="tomate", dias_sin_agua=3), Fact(planta="lechuga", dias_sin_agua=2)))
    def regar_planta(self):
        print("Regar la planta según su tipo.")

# OPERADOR NOT EN LAS REGLAS
class AsistenteCultivo(KnowledgeEngine):

    @Rule(Fact(planta="tomate"), NOT(Fact(fertilizada_recientemente=True)))
    def fertilizar_planta(self):
        print("Fertilizar el tomate, ya que no ha sido fertilizado recientemente.")

# COMBINANDO LOS OPERADORES LÓGICOS
class AsistenteCultivo(KnowledgeEngine):

    @Rule(OR(Fact(planta="tomate", dias_sin_agua=3), Fact(planta="lechuga", dias_sin_agua=2)), NOT(Fact(tiempo="lluvioso"))) #SI la planta es tomate o lechuga con sus respectivos días sin agua Y NO es un tiempo lluvioso entonces se cumple la regla
    def regar_planta(self):
        print("Regar la planta, siempre que no esté lloviendo.")

# ACCIONES LUEGO DE LAS REGLAS (cuando se cumple una regla)
class Plant(Fact):
    """Info abouyt the plant."""
    pass

class Environment(Fact):
    """The environmental conditions affecting the plant."""
    pass

class PlantCareAssistant(KnowledgeEngine):
    @Rule(AND(Plant(type="tomato", water_level="low"), Environment(sunligh="high", humidity="medium")))
    def tomato_care(self):
        # Uso de condiciones en las secuencias
        if self.get_fact(Environment).temperature > 30:
            print("Provide partial shade since it's very hot.")
        else:
            print("Water the tomato plant more frequently and check for sunburn")

    @Rule(OR(Plant(type="cucumber", water_level="high"),   Environment(humidity="high")))
    def cucumber_care(self):
        # Acción condicional en las consecuencias
        if self.get_fact(Plant).pest_present: #get_fact es una función hipótetica, no nativa
            print("Treat cucumber for pests due to high humidity.")
        else:
            print("Reduce watering the cucumber an ensure good air circulation.")
    # Lógica similiar se puede aplicar a otras reglas
    
