# Importamos rdflib
import rdflib
from rdflib import Graph

g = Graph()

# Cargamos el grafo en formato turtle
g.parse("/content/data.ttl", format="ttl")


# Guardaremos la ontologia en formato xml
g.serialize(destination='outputio1.xml', format='xml')

# format puede tener los siguientes valores https://rdflib.readthedocs.io/en/stable/plugin_serializers.html

from rdflib import Literal, BNode, URIRef

# Creamos un grafo vacio
g = rdflib.Graph()

# Cargar un grafo remotamente desde una url (al no indicarle el formato, lo identifica automáticamente)
g.parse("http://www.w3.org/People/Berners-Lee/card")


# Guardaremos la ontologia en formato xml
g.serialize(destination='outputio2.ttl', format='ttl')