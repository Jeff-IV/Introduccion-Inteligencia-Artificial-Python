# Importar rdflib y componentes RDF
import rdflib
from rdflib import Graph, Literal, BNode, Namespace, RDF, FOAF

# Creamos un grafo vacio y definimos un namespace
g = Graph()
mm = Namespace('http://mundo.mundial.org/persona/')

# Crear un recurso (RDF URI node) y sus tripletas asociadas
pedro = mm.pedro
maria = mm.maria

g.add((pedro, RDF.type, FOAF.Person))
g.add((pedro, FOAF.name, Literal('Pedro')))
g.add((pedro, FOAF.age, Literal(22)))

g.add((maria, RDF.type, FOAF.Person))
g.add((maria, FOAF.name, Literal('Maria')))
g.add((maria, FOAF.age, Literal(25)))

g.add((pedro, FOAF.knows, maria))

# Imprimir el número de "tripletas" en el Grafo
print(f"Grafo g tiene inicialmente {len(g)} statements.")

# Recorrer e imprimir las tripletas
for s, p, o in g:
    print(s, p, o)

# Modificar el valor de una propiedad con el método set
g.set((pedro, FOAF.age, Literal(23)))

# Eliminar la tripleta pedro conoce a maria
g.remove((pedro, FOAF.knows, maria))

# Eliminar todas las tripletas que se refieren a maria usando None
g.remove((maria, None, None))

# Imprimir el número de "tripletas" en el Grafo
print(f"Grafo g tiene finalmente {len(g)} statements.")

# Recorrer e imprimir las tripletas
for s, p, o in g:
    print(s, p, o)