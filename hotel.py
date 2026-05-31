class Hotel:
    def __init__(self):
        self.quartos = {}

    def reservar_quarto(self, numero):
        if self.quartos.get(numero, False):
            raise ValueError("Quarto já está reservado.")

        self.quartos[numero] = True
        return True

    def cancelar_reserva(self, numero):
        if not self.quartos.get(numero, False):
            raise ValueError("Quarto não está reservado.")

        self.quartos[numero] = False
        return True

    def verificar_disponibilidade(self, numero):
        return not self.quartos.get(numero, False)