import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

class No:
    def __init__(self, valor):
        self.valor = valor
        self.ant = None   # ponteiro para o anterior
        self.prox = None  # ponteiro para o próximo

class ListaDupla:
    def __init__(self):
        self.inicio = None  # head
        self.fim = None     # tail
        self._tam = 0

    def esta_vazia(self):
        return self._tam == 0

    def inserir_inicio(self, valor):
        novo = No(valor)
        if self.esta_vazia():
            self.inicio = self.fim = novo
        else:
            novo.prox = self.inicio
            self.inicio.ant = novo
            self.inicio = novo
        self._tam += 1
        print(f"[INSERIR INÍCIO] {valor} | tamanho = {self._tam}")

    def inserir_fim(self, valor):
        novo = No(valor)
        if self.esta_vazia():
            self.inicio = self.fim = novo
        else:
            novo.ant = self.fim
            self.fim.prox = novo
            self.fim = novo
        self._tam += 1
        print(f"[INSERIR FIM] {valor} | tamanho = {self._tam}")

    def buscar(self, valor):
        atual = self.inicio
        pos = 0
        while atual:
            if atual.valor == valor:
                print(f"[BUSCAR] {valor} encontrado na posição {pos}.")
                return atual
            atual = atual.prox
            pos += 1
        print(f"[BUSCAR] {valor} não encontrado.")
        return None

    def remover(self, valor):
        no = self.buscar(valor)
        if not no:
            print(f"[REMOVER] {valor} não existe na lista.")
            return False

        # Ajusta ponteiros dos vizinhos
        if no.ant:
            no.ant.prox = no.prox
        else:
            # removendo o primeiro
            self.inicio = no.prox

        if no.prox:
            no.prox.ant = no.ant
        else:
            # removendo o último
            self.fim = no.ant

        self._tam -= 1
        print(f"[REMOVER] {valor} removido | tamanho = {self._tam}")
        return True

    def percorrer_direto(self):
        """head -> tail"""
        atual = self.inicio
        ordem = []
        while atual:
            ordem.append(atual.valor)
            atual = atual.prox
        print("Direto (head → tail):", " <-> ".join(map(str, ordem)) if ordem else "lista vazia")
        return ordem

    def percorrer_inverso(self):
        """tail -> head"""
        atual = self.fim
        ordem = []
        while atual:
            ordem.append(atual.valor)
            atual = atual.ant
        print("Inverso (tail → head):", " <-> ".join(map(str, ordem)) if ordem else "lista vazia")
        return ordem

    def __len__(self):
        return self._tam

if __name__ == "__main__":
    ld = ListaDupla()

    # Inserções
    ld.inserir_inicio(20)
    ld.inserir_fim(30)
    ld.inserir_inicio(10)
    ld.inserir_fim(40)

    # Percursos
    ld.percorrer_direto()   # 10 <-> 20 <-> 30 <-> 40
    ld.percorrer_inverso()  # 40 <-> 30 <-> 20 <-> 10

    # Buscar e remover
    ld.buscar(30)
    ld.remover(30)

    # Novos percursos após remover
    ld.percorrer_direto()   # 10 <-> 20 <-> 40
    ld.percorrer_inverso()  # 40 <-> 20 <-> 10
