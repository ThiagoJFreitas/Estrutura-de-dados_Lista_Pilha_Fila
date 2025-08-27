class Pilha:
    def __init__(self):
        self.itens = []

    def push(self, valor):
        self.itens.append(valor)

    def pop(self):
        if not self.isEmpty():
            return self.itens.pop()
        return None

    def top(self):
        if not self.isEmpty():
            return self.itens[-1]
        return None

    def isEmpty(self):
        return len(self.itens) == 0


def parenteses_balanceados(expressao):
    pilha = Pilha()
    
    for char in expressao:
        if char == "(":
            pilha.push(char)
        elif char == ")":
            if pilha.isEmpty():  # mais ) do que (
                return False
            pilha.pop()

    # Se sobrar algo na pilha, tem mais ( do que )
    return pilha.isEmpty()


# Exemplos de uso
expressoes = [
    "(2+3)*(5-1)",    # balanceada
    "((1+2)*3)",      # balanceada
    "((2+5)",         # faltou fechar
    "(3+2))*(1+1)"    # fechou a mais
]

for e in expressoes:
    if parenteses_balanceados(e):
        print(f"Expressao '{e}' esta balanceada ")
    else:
        print(f"Expressao '{e}' NaO esta balanceada ")
