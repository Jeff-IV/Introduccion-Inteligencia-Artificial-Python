import collections.abc
if not hasattr(collections, 'Mapping'):
    collections.Mapping = collections.abc.Mapping

from experta import Fact, KnowledgeEngine, Rule

class Book(Fact):
    """Hecho que representa un libro"""
    pass

class UserPreference(Fact):
    """Hecho que representa la pregferencia de un usuario"""
    pass


class BookRecommender(KnowledgeEngine):
    @Rule(UserPreference(genre="Fantasy"))
    def recommend_fantasy(self):
        print("Recomendamos leer más libros de Fantasía")

    @Rule(UserPreference(genre="Science Fiction"), Book(genre="Science Fiction", author="Isaac Asimov")) #ES UN AND 
    def recommend_sci_fi_author(self):
        print("Dado tu interés en ciencia ficción, te recomendamos leer más libros de Isaac Asimov.")


engine = BookRecommender()
engine.reset()
engine.declare(UserPreference(genre="Fantasy"))
engine.declare(UserPreference(genre="Science Fiction"))
engine.declare(Book(title="Foundation", author="Isaac Asimov", genre="Science Fiction"))
engine.run()

