class Tree:
    def __init__(self):
        self.raiz = None
    
    def insere(self, valor):
        if self.raiz == None:
            self.raiz = No(valor)
        else:
            self.raiz.insere(valor)
            

class No:
    def __init__(self, valor):
        self.info = valor 
        self.esq = None
        self.dir = None

    def insere(self, valor):
        if valor < self.info:
            if self.esq == None:
                print(self.info)
                self.esq = No(valor) 
                
            else:
                print(self.info)
                self.esq.insere(valor)
                
        else:

            if self.dir == None:
                print(self.info)
                self.dir = No(valor)
                
            else:
                print(self.info)
                self.dir.insere(valor)
                
                

        