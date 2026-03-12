class Persona:
    def __init__(self):
        self.edad = 18
        self.nombre = "Carlos"
        print("Se ha creado a", self.nombre, "de", self.edad)

    def hablar(self, palabras):
        print(self.nombre, ":", palabras)

Carlos = Persona()
Carlos.hablar ("Hola estoy hablando")
