

class Tree:
    def __init__(self):
        self.raiz = None
    def insere(self, valor):
        if self.raiz == None:
            self.raiz = No(valor)
        else:
            self.raiz.insere(valor)
    def busca(self, valor):
        if self.raiz == None:
            return False
        else:
            return self.raiz.busca(valor)
    def inOrdem(self):
        if self.raiz != None:
            self.raiz.inOrdem()

    def preOrdem(self):
        if self.raiz != None:
            self.raiz.preOrdem()

    def posOrdem(self):
        if self.raiz != None:
            self.raiz.posOrdem()

    def qualOrdem(self):
        if self.raiz != None:
            self.raiz.qualOrdem()

    def inOrdem_valor(self, valor):
        if self.raiz != None:
            return self.raiz.inOrdem_valor(valor)

    def printFolhas(self):
        if self.raiz != None:
            self.raiz.printFolhas()

    def soma(self):
        if self.raiz != None:
            return self.raiz.soma()
            
    def somaFolhas(self):
        if self.raiz != None:
            return self.raiz.somaFolhas()
    def altura(self):
        if self.raiz != None:
            return self.raiz.altura()

    def h(self,valor):
        if self.raiz != None:
            return self.raiz.h(valor)

    def quant(self, valor):
        if self.raiz != None:
            return self.raiz.quant(valor)

    def maisdir(self):
        if self.raiz != None:
            return self.raiz.maisdir()

    def maisesq(self):
        if self.raiz != None:
            return self.raiz.maisesq()

    def printCaminho(self, valor):
        if self.raiz != None:
            return self.raiz.printCaminho(valor)
        


class No:
    def __init__(self, valor):
        self.info = valor
        self.esq = None
        self.dir = None

    def insere(self, valor):
        if valor < self.info:
            if self.esq == None:
                self.esq = No(valor)
            else:
                self.esq.insere(valor)
        else:
            if self.dir == None:
                self.dir = No(valor)
            else:
                self.dir.insere(valor)


    def busca(self, valor):
        if valor == self.info:
            return True
        elif valor < self.info:
            if self.esq == None:
                return False
            else:
                return self.esq.busca(valor)
        else:
            if self.dir == None:
                return False
            else:
                return self.dir.busca(valor)

    

      
    def inOrdem(self):
        if self.esq != None:
            self.esq.inOrdem()
        print(self.info,end=" ")
        if self.dir != None:
            self.dir.inOrdem()

    def preOrdem(self):
        print(self.info,end=" ")
        if self.esq != None:
            self.esq.preOrdem()
        if self.dir != None:
            self.dir.preOrdem()

    def posOrdem(self):
        if self.esq != None:
            self.esq.posOrdem()
        if self.dir != None:
            self.dir.posOrdem()
        print(self.info,end=" ")

    def qualOrdem(self):
        if self.dir != None:
            self.dir.qualOrdem()
        print(self.info,end=" ")
        if self.esq != None:
            self.esq.qualOrdem()

    def inOrdem_valor(self, valor):
        if valor == self.info:
            if self.esq != None:
                self.esq.inOrdem()
            print(self.info,end=" ")
            if self.dir != None:
                self.dir.inOrdem()
        elif valor < self.info:
            if self.esq == None:
                return False
            
            else:
                return self.esq.inOrdem_valor(valor)
        else:
            if self.dir == None:
                return False
            else:
                return self.dir.inOrdem_valor(valor)

    def printFolhas(self):
        if self.esq != None:
            self.esq.printFolhas()
        if self.esq == None and self.dir == None:
            print(self.info, end=" ")
        if self.dir != None:
            self.dir.printFolhas()

    def soma(self):
        total = self.info
        if self.esq != None:
            total += self.esq.soma()
        if self.dir != None:
            total += self.dir.soma()
        return total


    def somaFolhas(self):
        total = 0
        if self.esq==None and self.dir==None:
            total = self.info
        if self.esq != None:
            total += self.esq.somaFolhas()
        if self.dir != None:
            total += self.dir.somaFolhas()
        return total

    def altura(self):
        hesq=hdir=-1
        if self.esq!=None:
            hesq=self.esq.altura()
        if self.dir!=None:
            hdir=self.dir.altura()
        return 1 + max(hesq, hdir)

    def h(self, valor):
        if valor == self.info:
            return self.altura()
        elif valor < self.info:
            if self.esq == None:
                return False
            else:
                return self.esq.h(valor)
        else:
            if self.dir == None:
                return False
            else:
                return self.dir.h(valor)

    def quant(self,valor):
        total = 0
        if self.info == valor:
            total = 1
        if self.esq != None:
            total += self.esq.quant(valor)
        if self.dir != None:
            total += self.dir.quant(valor)
        return total

    def maisdir(self):
        if self.dir!=None:
            return self.dir.maisdir()+ self.info
        else:
            return self.info

    def maisesq(self):
        if self.esq!=None:
            return self.esq.maisesq()
        else:
            return self.info

    def printCaminho(self, valor):
        if valor == self.info:
            print(self.info, end=" ")
            return True
        elif valor < self.info:
            if self.esq == None:
                return False
            else:
                print(self.info, end=" ")
                return self.esq.printCaminho(valor)
        else:
            if self.dir == None:
                return False
            else:
                print(self.info, end=" ")
                return self.dir.printCaminho(valor)
        
t = Tree()
t.insere(4)
t.insere(2)
t.insere(1)
t.insere(3)
t.insere(6)
t.insere(8)
t.insere(7)
print(t.busca(7))


t.inOrdem()
print("   -inOrdem")


t.preOrdem()
print("   -preOrdem")

t.posOrdem()
print("   -posOrdem")

t.qualOrdem()
print("   -qualOrdem")

t.inOrdem_valor(2)
print("    -inOrdemValor")

t.printFolhas()

print("    -printFolhas")

print("\n")
print("    -soma arvore")
print(t.soma())
print("    -soma folhas")
print(t.somaFolhas())
print("    -altura da arvore")
print(t.altura())
print(t.h(2))
print(t.quant(4))
print("\n ")
print(t.maisdir())
print("\n")
print(t.maisesq())
print("\n print caminho")
t.printCaminho(3)


    
