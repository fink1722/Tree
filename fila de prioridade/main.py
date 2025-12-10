from fila_dinamica import fila_dinamica
class fila_prioridade:
    def __init__(self):
        self.fila1 = fila_dinamica()
        self.fila2 = fila_dinamica()
        self.fila3 = fila_dinamica()
        self.fila4 = fila_dinamica()

    def inserir(self, valor, prioridade):
        if prioridade == 4:
            self.fila4.inserir(valor)
        elif prioridade == 3:
            self.fila3.inserir(valor)
        elif prioridade == 2:
            self.fila2.inserir(valor)
        elif prioridade == 1:
            self.fila1.inserir(valor)

    def remover(self):
        if not self.fila4.esta_vazia():
            self.fila4.remover()
        elif not self.fila3.esta_vazia():
            self.fila3.remover()
        elif not self.fila2.esta_vazia():
            self.fila2.remover()
        elif not self.fila1.esta_vazia():
            self.fila1.remover()

    def esta_vazia(self):
        return self.fila0.esta_vazia() and self.fila1.esta_vazia() \
         and self.fila2.esta_vazia() and self.fila3.esta_vazia()

    def show(self):
        self.fila4.show()
        self.fila3.show()
        self.fila2.show()
        self.fila1.show()
