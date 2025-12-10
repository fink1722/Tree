import PilhaE

fraseC = []

frase = input("Digite uma frase: ")

qnt = 0

for i in frase:
    qnt += 1 

aux = 0

l = PilhaE.PilhaE(qnt)

for i in frase.strip("").split():
    for y in i:
        l.push(y)
        l.show()
        fraseC.append
        aux += 1
        if y == " ":
            for y in range(aux):
                fraseC.append
                l.pop()
                
    
    
        



print(fraseC)