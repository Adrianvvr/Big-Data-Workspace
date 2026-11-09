class Perro:
    def hacer_sonido(self):
        print("Guau")


class Gato:
    def hacer_sonido(self):
        print("Miau")


class Vaca:
    def hacer_sonido(self):
        print("Muuu")


def escuchar(animal):
    animal.hacer_sonido()


perro = Perro()
gato = Gato()
vaca = Vaca()

escuchar(perro)
escuchar(gato)
escuchar(vaca)


class MP3:
    def reproducir(self):
        print("Reproduciendo música")


class Video:
    def reproducir(self):
        print("Reproduciendo vídeo")


class Podcast:
    def reproducir(self):
        print("Reproduciendo podcast")


def reproducir_contenido(contenido):
    contenido.reproducir()


mp3 = MP3()
video = Video()
podcast = Podcast()

reproducir_contenido(mp3)
reproducir_contenido(video)
reproducir_contenido(podcast)