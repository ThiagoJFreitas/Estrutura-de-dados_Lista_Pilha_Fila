class Pilha:
    def __init__(self):
        self.itens = []

    def push(self, valor):
        self.itens.append(valor)

    def pop(self):
        if not self.isEmpty():
            return self.itens.pop()
        return None

    def isEmpty(self):
        return len(self.itens) == 0


def eh_palindromo(palavra):
    pilha = Pilha()
    
    # Coloca todas as letras da palavra na pilha
    for letra in palavra:
        pilha.push(letra)

    invertida = ""
    # Retira todas as letras da pilha para inverter
    while not pilha.isEmpty():
        invertida += pilha.pop()

    # Verifica se a palavra original é igual à invertida
    return palavra == invertida


# Exemplos de uso
palavras = ["arara", "radar", "python", "reviver"]

for p in palavras:
    if eh_palindromo(p):
        print(f"{p} e palindromo")
    else:
        print(f"{p} NaO e palindromo")
