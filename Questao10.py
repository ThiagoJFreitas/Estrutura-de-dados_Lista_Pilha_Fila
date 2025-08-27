import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

class Fila:
    def __init__(self):
        self.itens = []

    def enqueue(self, valor):
        self.itens.append(valor)
        print(f"[ENQUEUE] {valor} -> Fila: {self.itens}")

    def dequeue(self):
        if self.isEmpty():
            print("[DEQUEUE] Fila vazia! Nada a remover.")
            return None
        valor = self.itens.pop(0)
        print(f"[DEQUEUE] {valor} -> Fila: {self.itens}")
        return valor

    def isEmpty(self):
        return len(self.itens) == 0

    def __len__(self):
        return len(self.itens)

    def __str__(self):
        return str(self.itens)


def inverter_fila(fila: Fila):
    """
    Inverte os elementos da fila sem usar pilha.
    Estratégia:
      - para cada posição i, remove o elemento da frente
      - e insere de volta no final, até que os elementos fiquem invertidos.
    """
    n = len(fila)
    print("\n=== INVERTENDO FILA ===")
    for i in range(n - 1, -1, -1):   # do último até o primeiro
        # tira os primeiros i elementos e joga no fim
        for j in range(i):
            fila.enqueue(fila.dequeue())
        # agora o elemento desejado está na frente
        elem = fila.dequeue()
        fila.enqueue(elem)  # volta para o final na ordem invertida
        print(f"Após passo {n-i}: {fila}")
    print("=== FIM DA INVERSÃO ===\n")


# ---------------------- Demonstração ----------------------
if __name__ == "__main__":
    fila = Fila()

    # Lê N números (aqui exemplo fixo para aula)
    numeros = [10, 20, 30, 40, 50]
    print("Inserindo na fila:")
    for num in numeros:
        fila.enqueue(num)

    print("\nFila inicial:", fila)
    inverter_fila(fila)
    print("Fila invertida:", fila)
