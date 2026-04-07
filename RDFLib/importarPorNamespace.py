# Importamos rdflib
from rdflib import Graph, Literal, URIRef, Namespace

# rdflib tiene algunas ontologías y usando sus namespaces se pueden importar
from rdflib.namespace import FOAF, SKOS, DC, RDF

# Creamos un grafo vacio
g = Graph()

# Creamos un namespace
n = Namespace("http://example.org/")

# Creamos algunos recursos
n.aliciabarberis
n.bob
n.bookExample
n.book

# Vocabulario FOAF
g.add((n.aliciabarberis, RDF.type, FOAF.Person))
g.add((n.aliciabarberis, FOAF.name, Literal("Alicia")))
g.add((n.aliciabarberis, FOAF.mbox, URIRef("mailto:alicia-barberis@example.org")))
g.add((n.aliciabarberis, FOAF.knows, n.bob))

# Vocabulario Dublin core
g.add((n.bookExample, DC.title, Literal("El infierno de los vivos")))
g.add((n.bookExample, DC.creator, n.aliciabarberis))
g.add((n.bookExample, DC.date, Literal("2005-12-07")))
g.add((n.bookExample, DC.publisher, n.bob))


# Vocabulario SKOS core
g.add((n.book, RDF.type, SKOS.Concept))
g.add((n.book, SKOS.prefLabel, Literal("Libro")))
g.add((n.book, SKOS.altLabel, Literal("Ejemplar")))
g.add((n.book, SKOS.definition, Literal("Conjunto de hojas de papel, normalmente encuadernadas")))

# Podemos recorrer e imprimir las tripletas de la siguiente manera
for s, p, o in g:
    print(s, p, o)

# Consultar un grafo al evaluar un componente especifico
for s, p, o in g:

    #filtramos las tripletas por una condicion
    if ("http://xlmns.com/foaf/0'.1/name" == str(p)):
        print(s, o)