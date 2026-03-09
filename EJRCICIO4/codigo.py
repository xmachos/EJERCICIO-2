class Jugador:
    def __init__(self, nombre, diamantes):
        self.nombre = nombre
        self.diamantes = diamantes

    def stacks_diamantes(self):
        stacks = self.diamantes // 64
        return stacks


class ServidorMinecraft:
    def __init__(self):
        self.jugadores = []
    def agregar_jugador(self, jugador):
        if len(self.jugadores) < 10:
            self.jugadores.append(jugador)
            print("Jugador agregado:", jugador.nombre)
        else:
            print("El servidor esta lleno")
    def ver_stacks(self):
        for jugador in self.jugadores:
            stacks = jugador.stacks_diamantes()
            print("Jugador:", jugador.nombre)
            print("Diamantes:", jugador.diamantes)
            print("Stacks:", stacks)
            print("-------------------")
    def jugador_mas_diamantes(self):
        if len(self.jugadores) == 0:
            print("No hay jugadores")
            return
        mayor = self.jugadores[0]
        for jugador in self.jugadores:
            if jugador.diamantes > mayor.diamantes:
                mayor = jugador
        print("Jugador con mas diamantes:", mayor.nombre)
        print("Diamantes:", mayor.diamantes)
    def total_diamantes(self):
        total = 0
        for jugador in self.jugadores:
            total = total + jugador.diamantes
        print("Total de diamantes en el servidor:", total)
servidor = ServidorMinecraft()
j1 = Jugador("pedro", 120)
j2 = Jugador("Alex", 70)
j3 = Jugador("juanito", 40)
j4 = Jugador("panchito", 200)
servidor.agregar_jugador(j1)
servidor.agregar_jugador(j2)
servidor.agregar_jugador(j3)
servidor.agregar_jugador(j4)
print()
print("Stacks de cada jugador")
servidor.ver_stacks()
print()
servidor.jugador_mas_diamantes()
print()
servidor.total_diamantes()