from rdflib import Graph, Namespace, URIRef, Literal
from rdflib.namespace import RDF , FOAF

#------------------------ EJEMPLO 1 ----------------------------------
# Crear un nuevo grafo RDF
g = Graph()

# Namespaces

EX = Namespace("http://example.org/animals#")
g.bind("ex", EX)
g.bind("foaf", FOAF)

# RECURSO URI: León
leon = URIRef(EX.Leon)
g.add((leon, RDF.type, EX.Mamifero))
g.add((leon, FOAF.name, Literal("Simba")))
g.add((leon, EX.edad, Literal(5)))
g.add((leon, EX.especie, Literal("Panthera leo")))

# Imprimier el número de "tripletas" en el grafo
print(f"Grafo g tiene {len(g)} statements.")

# Imprimir el grafo entero en el formato RDF Turtle
print(g.serialize(format="turtle"))

#------------------------ EJEMPLO 2 ----------------------------------
from rdflib import BNode

# Nodo en blanco: Pajaro sin nombre
unknown = BNode()
g.add((unknown, RDF.type, EX.Ave))
g.add((unknown, FOAF.name, Literal("Pajaro sin nombre")))
g.add((unknown, EX.color, Literal("Amarillo")))

# imprimir el número de "tripletas en el grafo"
print(f"Grafo g tiene {len(g)} statements.")

# Imprimir el grafo entero en el formato RDF Turtle
print(g.serialize(format="turtle"))


# Recorrer cada una de las tripletas e identificar sujeto, predicado y objeto
print(f"Grafo g tiene {len(g)} statements.")

for s, p, o in g:
    res = ""

    if (type(s) is URIRef):
        res += "URI"
    elif (type(s) is BNode):
        res += "blank"

    if (type(p) is URIRef):
        res += " URI "

    if (type(o) is URIRef):
        res += "URI"
    elif (type(o) is Literal):
        res += "literal"
    elif (type(o) is BNode):
        res += "blank"

    print(res)
    print( s, p, o)

# EJEMPLO CON LISTA 
from rdflib.namespace import XSD
from rdflib.collection import Collection

# RECURSO URI: Elefante
elephant = URIRef(EX.Elefante)
g.add((elephant, RDF.type, EX.Mamifero))
g.add((elephant, FOAF.name, Literal("Dumbo", lang="es"))) #literal con lenguaje español
g.add((elephant, EX.edad, Literal(10)))
g.add((elephant, EX.numeroPatas, Literal(4, datatype=XSD.integer))) #literal con tipo int

# 🍃 Lista RDF (Colección): Alimentos favoritos del elefante
favorite_foods = BNode()
Collection(g, favorite_foods, [
    Literal("Hojas"),
    Literal("Frutas"),
    Literal("Caña")
])
g.add((elephant, EX.alimentosFavoritos, favorite_foods))

# Imprimir el Grafo entero en el formato RDF Turtle
print(g.serialize(format="turtle"))

# Guardar el grafo en un archivo Turtle
g.serialize("animales.rdf", format="turtle")

