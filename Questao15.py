# (opcional no Windows) garantir acentos
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


class NoMusica:
    def __init__(self, titulo):
        self.titulo = titulo
        self.ant = None
        self.prox = None

    def __repr__(self):
        return f"NoMusica({self.titulo!r})"


class Playlist:
    """
    Lista duplamente encadeada CIRCULAR:
      - head aponta para a primeira música
      - head.ant aponta para a última (estrutura circular)
      - ponteiro 'atual' indica a música em reprodução
    """
    def __init__(self):
        self.head = None
        self.atual = None
        self._tam = 0

    def vazia(self):
        return self._tam == 0

    def adicionar_fim(self, titulo):
        """Adiciona música no fim da playlist."""
        novo = NoMusica(titulo)
        if self.vazia():
            # primeiro nó: aponta para si mesmo (circular)
            novo.prox = novo.ant = novo
            self.head = self.atual = novo
        else:
            # inserir antes do head (no fim)
            tail = self.head.ant
            tail.prox = novo
            novo.ant = tail
            novo.prox = self.head
            self.head.ant = novo
        self._tam += 1
        print(f"[ADD] '{titulo}' adicionada (tamanho={self._tam})")

    def _encontrar(self, titulo):
        """Retorna o nó da primeira ocorrência do título, ou None."""
        if self.vazia():
            return None
        p = self.head
        for _ in range(self._tam):
            if p.titulo == titulo:
                return p
            p = p.prox
        return None

    def remover(self, titulo):
        """Remove a primeira ocorrência da música 'titulo'."""
        no = self._encontrar(titulo)
        if not no:
            print(f"[REMOVER] '{titulo}' não encontrada.")
            return False

        if self._tam == 1:
            # único elemento
            self.head = self.atual = None
        else:
            # ajustar vizinhos
            no.ant.prox = no.prox
            no.prox.ant = no.ant
            # se era o head, avançar head
            if no is self.head:
                self.head = no.prox
            # se era a atual, mover atual para a próxima
            if no is self.atual:
                self.atual = no.prox
        self._tam -= 1
        print(f"[REMOVER] '{titulo}' removida (tamanho={self._tam})")
        return True

    def proxima(self):
        """Avança para a próxima música (wrap automático)."""
        if self.vazia():
            print("[NEXT] Playlist vazia.")
            return None
        self.atual = self.atual.prox
        print(f"[NEXT] Agora tocando: {self.atual.titulo}")
        return self.atual.titulo

    def anterior(self):
        """Volta para a música anterior (wrap automático)."""
        if self.vazia():
            print("[PREV] Playlist vazia.")
            return None
        self.atual = self.atual.ant
        print(f"[PREV] Agora tocando: {self.atual.titulo}")
        return self.atual.titulo

    def tocar(self):
        """Mostra a música atual."""
        if self.vazia():
            print("[PLAY] Playlist vazia.")
            return None
        print(f"[PLAY] Tocando: {self.atual.titulo}")
        return self.atual.titulo

    def listar(self):
        """Mostra a playlist em ordem, marcando a atual com (*)"""
        if self.vazia():
            print("Playlist: (vazia)")
            return []
        itens = []
        p = self.head
        for _ in range(self._tam):
            marca = "*" if p is self.atual else " "
            itens.append(f"{marca} {p.titulo}")
            p = p.prox
        print("Playlist:\n  " + "\n  ".join(itens))
        return itens


# ----------------- Demonstração -----------------
if __name__ == "__main__":
    pl = Playlist()
    pl.adicionar_fim("Intro")
    pl.adicionar_fim("Stay")
    pl.adicionar_fim("Horizons")
    pl.adicionar_fim("Sunrise")

    pl.listar()
    pl.tocar()

    pl.proxima()
    pl.proxima()
    pl.anterior()

    pl.remover("Stay")
    pl.listar()

    pl.proxima()
    pl.tocar()
