import rdflib
from rdflib import Graph, Literal, BNode, Namespace, FOAF

g = Graph()
n = Namespace('http://profesores.edu.co/')

p1 = n.Jaime
p2 = n.Alejandro
v = Literal(40)
g.add((p1, FOAF.age, v))
g.add((p1, FOAF.name, Literal("Jaime")))
g.add((p2, FOAF.name, Literal("Alejandro")))
g.add((p2, FOAF.age, Literal(20)))

# Caso1: Consulta simple
print("Caso1")
if (p1, FOAF.age, v) in g:
    print ("Jaime tiene edad")

# Caso2: Consulta usando método triples y None
print("Caso2")
for s, p, o in g.triples((None, FOAF.age, None)):
    print(s, p, o)

# Caso3: Consulta usando método triples y None
print("Caso3")
for s, p, o in g.triples((p1, None, None)):
    print(s, p, o)