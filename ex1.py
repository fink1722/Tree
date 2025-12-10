

frase = 'o gato gato'

p1 = Pilha.Pilha()

palavra = frase.split()

for i in palavra:
    if p1.esta_vazia():
        p1.pus(i)
    else:
        if i!= p1.gettopo():
            p1.push(i)
