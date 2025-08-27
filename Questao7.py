import sys
try:
    # força saída do terminal para UTF-8
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

from dataclasses import dataclass

@dataclass
class Cliente:
    nome: str
    tempo_atendimento: int  # em minutos

class Fila:
    def __init__(self):
        self.itens = []

    def enqueue(self, valor: Cliente):
        self.itens.append(valor)
        print(f"[ENQUEUE] {valor.nome:>10} entrou na fila (atendimento: {valor.tempo_atendimento} min). "
              f"Fila agora: {[c.nome for c in self.itens]}")

    def dequeue(self):
        if self.isEmpty():
            print("[DEQUEUE] Fila vazia! Ninguém para chamar.")
            return None
        valor = self.itens.pop(0)
        print(f"[DEQUEUE] Chamando {valor.nome:>10} | Fila agora: {[c.nome for c in self.itens]}")
        return valor

    def isEmpty(self):
        return len(self.itens) == 0

    def __len__(self):
        return len(self.itens)


class FilaBanco:
    def __init__(self):
        self.fila = Fila()

    def chegada(self, cliente: Cliente):
        self.fila.enqueue(cliente)

    def simular(self):
        tempo_atual = 0
        ordem_chamada = []
        tempos_espera = []

        print("\n=== INÍCIO DA SIMULAÇÃO (1 caixa) ===")
        print(f"Tempo inicial: {tempo_atual} min\n")

        while not self.fila.isEmpty():
            cliente = self.fila.dequeue()
            if cliente is None:
                break

            tempo_espera = tempo_atual
            print(f"-> {cliente.nome} foi chamado no minuto {tempo_atual} "
                  f"(esperou {tempo_espera} min). "
                  f"Tempo de atendimento: {cliente.tempo_atendimento} min.")

            tempo_atual += cliente.tempo_atendimento

            ordem_chamada.append(cliente.nome)
            tempos_espera.append(tempo_espera)

            print(f"   [RELÓGIO] Tempo agora: {tempo_atual} min\n")

        total_clientes = len(ordem_chamada)
        media_espera = (sum(tempos_espera) / total_clientes) if total_clientes > 0 else 0.0

        print("=== FIM DA SIMULAÇÃO ===")
        # aqui mantemos a seta → (U+2192)
        print("Ordem de chamada:", " → ".join(ordem_chamada) if ordem_chamada else "Nenhum")
        print(f"Clientes atendidos: {total_clientes}")
        print(f"Média de espera: {media_espera:.1f} min por cliente")
        print(f"Tempo final de simulação (último atendimento terminou em): {tempo_atual} min")

        return ordem_chamada, tempos_espera, tempo_atual


# Demonstração
if __name__ == "__main__":
    chegadas = [
        Cliente("Ana",   5),
        Cliente("Bruno", 3),
        Cliente("Carla", 8),
        Cliente("Diego", 2),
        Cliente("Eva",   4),
    ]

    sim = FilaBanco()
    print("Enfileirando clientes:")
    for c in chegadas:
        sim.chegada(c)

    sim.simular()
