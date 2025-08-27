# (Opcional no Windows) garante que acentos apareçam no terminal
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

from dataclasses import dataclass

@dataclass
class Documento:
    nome: str
    paginas: int

class FilaCircular:
    """
    Fila circular de tamanho fixo usando vetor.
    - Enqueue insere em 'tras'
    - Dequeue remove de 'frente'
    - Índices avançam com módulo (wrap-around)
    """
    def __init__(self, capacidade: int):
        assert capacidade > 0, "Capacidade deve ser > 0"
        self.cap = capacidade
        self.vet = [None] * capacidade
        self.frente = 0
        self.tras = 0
        self.tam = 0

    def isEmpty(self):
        return self.tam == 0

    def isFull(self):
        return self.tam == self.cap

    def enqueue(self, x):
        if self.isFull():
            print(f"[ENQUEUE] Fila cheia! Não foi possível enfileirar: {x}")
            return False
        self.vet[self.tras] = x
        self.tras = (self.tras + 1) % self.cap
        self.tam += 1
        self._print_estado(acao=f"ENQUEUE {getattr(x, 'nome', x)}")
        return True

    def dequeue(self):
        if self.isEmpty():
            print("[DEQUEUE] Fila vazia! Nada a remover.")
            return None
        x = self.vet[self.frente]
        self.vet[self.frente] = None
        self.frente = (self.frente + 1) % self.cap
        self.tam -= 1
        self._print_estado(acao=f"DEQUEUE {getattr(x, 'nome', x)}")
        return x

    def peek(self):
        if self.isEmpty():
            return None
        return self.vet[self.frente]

    def __len__(self):
        return self.tam

    # Utilitário para mostrar o estado interno de forma didática
    def _print_estado(self, acao=""):
        ordem = []
        i = self.frente
        for _ in range(self.tam):
            ordem.append(getattr(self.vet[i], "nome", self.vet[i]))
            i = (i + 1) % self.cap
        print(f"[{acao}] frente={self.frente} | tras={self.tras} | tam={self.tam} | cap={self.cap}")
        print(f"   Vetor bruto: {[(getattr(x, 'nome', None) if x else None) for x in self.vet]}")
        print(f"   Ordem lógica (frente→tras): {ordem}\n")


class SpoolerImpressao:
    """
    Simulador simples de um spooler com 1 impressora.
    Processa documentos em ordem FIFO.
    """
    def __init__(self, capacidade_fila: int):
        self.fila = FilaCircular(capacidade_fila)
        self.tempo_atual = 0  # "Relógio" da simulação (minutos simbólicos)

    def enviar(self, doc: Documento):
        print(f"Enviando para impressão: {doc.nome} ({doc.paginas} pág.)")
        ok = self.fila.enqueue(doc)
        if not ok:
            print(f" -> {doc.nome} NÃO entrou (fila cheia). Tente novamente após liberar espaço.\n")

    def processar(self):
        print("\n=== INÍCIO DA SIMULAÇÃO DE IMPRESSÃO ===")
        print(f"Tempo inicial: {self.tempo_atual} min\n")

        while not self.fila.isEmpty():
            doc = self.fila.dequeue()
            if doc is None:
                break

            print(f"[IMPRIMINDO] {doc.nome}: {doc.paginas} página(s)")
            # Processa o documento todo (mantém FIFO estrita)
            for i in range(1, doc.paginas + 1):
                # cada página leva 1 "minuto" simbólico
                self.tempo_atual += 1
                print(f"   - Página {i}/{doc.paginas} concluída | relógio = {self.tempo_atual} min")
            print(f"[CONCLUÍDO] {doc.nome} finalizado no minuto {self.tempo_atual}\n")

        print("=== FIM DA SIMULAÇÃO ===")
        print(f"Tempo total decorrido: {self.tempo_atual} min\n")


# ------------------ Demonstração didática ------------------
if __name__ == "__main__":
    spooler = SpoolerImpressao(capacidade_fila=3)

    # 1) Enfileira 3 documentos (lotando a fila)
    spooler.enviar(Documento("TCC_Ana",   3))
    spooler.enviar(Documento("Relatorio", 2))
    spooler.enviar(Documento("Prova_ED",  4))

    # 2) Tenta enfileirar com a fila cheia (vai falhar)
    spooler.enviar(Documento("Slides",    5))

    # 3) Processa um documento (libera espaço e mostra wrap-around depois)
    spooler.processar()

    # 4) Enfileira mais documentos (reutilizando espaços do vetor pela circularidade)
    spooler.enviar(Documento("Artigo",    2))
    spooler.enviar(Documento("Notas",     1))

    # 5) Processa o restante
    spooler.processar()
