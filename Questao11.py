import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

class Node:
    """Classe para representar um nó da lista encadeada"""
    def __init__(self, valor):
        self.valor = valor
        self.prox = None  # aponta para o próximo nó


class ListaEncadeada:
    """Lista encadeada simples"""
    def __init__(self):
        self.inicio = None

    def inserir_inicio(self, valor):
        """Insere no início da lista"""
        novo = Node(valor)
        novo.prox = self.inicio  # o próximo do novo passa a ser o antigo início
        self.inicio = novo
        print(f"[INSERIR INÍCIO] {valor} foi inserido no início da lista.")

    def inserir_fim(self, valor):
        """Insere no final da lista"""
        novo = Node(valor)
        if self.inicio is None:
            self.inicio = novo
            print(f"[INSERIR FIM] {valor} foi inserido como primeiro nó (lista estava vazia).")
            return
        atual = self.inicio
        while atual.prox:  # caminha até o último nó
            atual = atual.prox
        atual.prox = novo
        print(f"[INSERIR FIM] {valor} foi inserido no final da lista.")

    def remover(self, valor):
        """Remove a primeira ocorrência de 'valor' da lista"""
        if self.inicio is None:
            print("[REMOVER] Lista vazia. Nada a remover.")
            return False

        # Caso especial: remover o primeiro nó
        if self.inicio.valor == valor:
            self.inicio = self.inicio.prox
            print(f"[REMOVER] Valor {valor} removido do início da lista.")
            return True

        # Caso geral: percorrer lista procurando o valor
        anterior = self.inicio
        atual = self.inicio.prox
        while atual:
            if atual.valor == valor:
                anterior.prox = atual.prox  # pula o nó atual
                print(f"[REMOVER] Valor {valor} removido da lista.")
                return True
            anterior = atual
            atual = atual.prox

        print(f"[REMOVER] Valor {valor} não encontrado na lista.")
        return False

    def buscar(self, valor):
        """Busca um valor na lista e retorna True/False"""
        atual = self.inicio
        pos = 0
        while atual:
            if atual.valor == valor:
                print(f"[BUSCAR] Valor {valor} encontrado na posição {pos}.")
                return True
            atual = atual.prox
            pos += 1
        print(f"[BUSCAR] Valor {valor} não encontrado na lista.")
        return False

    def mostrar(self):
        """Mostra todos os valores da lista encadeada"""
        valores = []
        atual = self.inicio
        while atual:
            valores.append(atual.valor)
            atual = atual.prox
        print("Lista:", " -> ".join(map(str, valores)) if valores else "vazia")

if __name__ == "__main__":
    lista = ListaEncadeada()

    lista.inserir_inicio(10)
    lista.inserir_fim(20)
    lista.inserir_fim(30)
    lista.inserir_inicio(5)

    lista.mostrar()

    lista.buscar(20)
    lista.buscar(99)

    lista.remover(5)
    lista.remover(30)
    lista.remover(100)

    lista.mostrar()
