class Fila:
    def __init__(self):
        self.itens = []  # vetor que representa a fila

    def enqueue(self, valor):
        """Insere um elemento no final da fila"""
        self.itens.append(valor)
        print(f"[ENQUEUE] {valor} entrou na fila | Fila agora: {self.itens}")

    def dequeue(self):
        """Remove e retorna o elemento do início da fila"""
        if not self.isEmpty():
            valor = self.itens.pop(0)  # remove o primeiro elemento
            print(f"[DEQUEUE] {valor} saiu da fila | Fila agora: {self.itens}")
            return valor
        else:
            print("[DEQUEUE] Fila vazia! Nada a remover.")
            return None

    def isEmpty(self):
        """Verifica se a fila está vazia"""
        return len(self.itens) == 0

    def __str__(self):
        return f"Fila: {self.itens}"

if __name__ == "__main__":
    fila = Fila()

    fila.enqueue(10)
    fila.enqueue(20)
    fila.enqueue(30)

    fila.dequeue()
    fila.dequeue()
    fila.dequeue()
    fila.dequeue()  # tentativa de remover em fila vazia
