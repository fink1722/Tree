class No:
    def __init__(self, valor, proximo):
        self.info = valor
        self.prox = proximo

class Ldse:
    def __init__(self):
        self.prim = self.ult = None
        self.quant = 0

    def inserir_inicio(self, valor):
        if self.quant == 0:
            self.prim = self.ult = No(valor, None)
        else:
            self.prim = No(valor, self.prim)
        self.quant+=1

    def inserir_fim(self, valor):
        if self.quant == 0:
            self.prim = self.ult = No(valor, None)
        else:
            self.ult.prox = self.ult = No(valor, None)
        self.quant+=1

    def show(self):
        aux = self.prim
        while aux != None:
            print(aux.info, end=' ')
            aux = aux.prox
        print('\n')

    def remover_fim(self):
        if self.quant ==1:
            self.prim = self.ult = None
        else:
            aux = self.prim
            while aux.prox != self.ult:
                aux = aux.prox
            aux.prox = None
            self.ult = aux
        self.quant -= 1

    def tamanhoa_atual(self):
        return self.quant

    def esta_vazia(self):
        return self.quant == 0

    def ver_primeiro(self):
        return self.prim.info
    
    def ver_ultimo(self):
        return self.ult.info

    def remover_irmaos(self, valor):
        if self.quant != 1 and self.quant != 0:
            anterior_do_anterior = None
            anterior = None
            atual = self.prim
            while atual != None and atual.info != valor:
                anterior_do_anterior = anterior
                anterior = atual
                atual = atual.prox
            if atual != None and atual.info == valor:
                if anterior != None and anterior == self.prim:
                    self.remover_inicio()
                else:
                    if anterior_do_anterior != None:
                        anterior_do_anterior.prox = atual
                        anterior = None
                        self.quant -= 1
                if atual.prox != None and atual.prox == self.ult:
                    self.remover_fim()
                else:
                    if atual.prox != None:
                        proximo = atual.prox
                        atual.prox = proximo.prox
                        proximo = None
                        self.quant -= 1


l = Ldse()

l.inserir_inicio(2)
l.inserir_inicio(3)
l.inserir_inicio(5)

l.inserir_fim(9)

l.show()

