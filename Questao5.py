class Pilha:
    def __init__(self):
        self.itens = []

    def push(self, valor):
        self.itens.append(valor)
        print(f"[PUSH] Empilhando {valor} | Pilha agora: {self.itens}")

    def pop(self):
        if self.isEmpty():
            print("[POP] Pilha vazia! Nada a remover.")
            return None
        valor = self.itens.pop()
        print(f"[POP] Desempilhando {valor} | Pilha agora: {self.itens}")
        return valor

    def isEmpty(self):
        return len(self.itens) == 0

    def __str__(self):
        return f"Pilha: {self.itens}"


def decimal_para_binario(n):
    """
    Converte um inteiro decimal n para string binária usando pilha.
    Mostra passo a passo do empilhamento dos restos e do desempilhamento.
    """
    print("="*60)
    print(f"Convertendo decimal -> binario: n = {n}")
    print("="*60)

    # Caso especial: 0 em binario é "0"
    if n == 0:
        print("Caso especial: 0 em binario é 0.")
        return "0"

    pilha = Pilha()

    numero = n
    # 1) Divide por 2, empilha restos
    while numero > 0:
        quociente = numero // 2
        resto = numero % 2
        print(f"Dividindo {numero} por 2 -> quociente={quociente}, resto={resto}")
        pilha.push(resto)
        numero = quociente

    # 2) Desempilha para formar o binario na ordem correta
    binario = ""
    print("\nFormando o binario desempilhando os restos:")
    while not pilha.isEmpty():
        bit = pilha.pop()
        binario += str(bit)

    print(f"\nResultado final: {n} em binario = {binario}")
    print("="*60 + "\n")
    return binario


# Exemplos de uso (para aula)
if __name__ == "__main__":
    for valor in [0, 1, 2, 5, 10, 25, 42]:
        decimal_para_binario(valor)
