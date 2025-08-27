# (Opcional no Windows) garante acentos no terminal
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

from dataclasses import dataclass

@dataclass
class Paciente:
    nome: str
    prioridade: bool  # True = prioritário (idoso/gestante), False = normal
    tempo_atendimento: int  # em minutos

class Fila:
    def __init__(self, nome="Fila"):
        self.nome = nome
        self.itens = []

    def enqueue(self, x):
        self.itens.append(x)
        print(f"[ENQUEUE] {x.nome:>10} entrou na {self.nome} "
              f"(prioritário={x.prioridade}, atendimento={x.tempo_atendimento} min). "
              f"{self.nome} agora: {[p.nome for p in self.itens]}")

    def dequeue(self):
        if self.isEmpty():
            print(f"[DEQUEUE] {self.nome} vazia! Ninguém para chamar.")
            return None
        x = self.itens.pop(0)
        print(f"[DEQUEUE] Chamando {x.nome:>10} da {self.nome} | "
              f"{self.nome} agora: {[p.nome for p in self.itens]}")
        return x

    def isEmpty(self):
        return len(self.itens) == 0

    def __len__(self):
        return len(self.itens)


class HospitalSim:
    """
    Simulação de atendimento com 2 filas:
      - Fila Prioritária (idosos/gestantes)
      - Fila Normal
    Regra: sempre atender primeiro da prioritária quando não vazia.
    1 médico (1 atendimento por vez) para fins didáticos.
    """
    def __init__(self):
        self.fila_prior = Fila("Fila Prioritária")
        self.fila_normal = Fila("Fila Normal")
        self.tempo = 0  # "relógio" da simulação (min)
        self.ordem_atendidos = []
        self.esperas = []  # tempos de espera de cada paciente chamado

    def chegada(self, paciente: Paciente):
        # Decide para qual fila vai
        if paciente.prioridade:
            self.fila_prior.enqueue(paciente)
        else:
            self.fila_normal.enqueue(paciente)

    def _proxima_fila(self):
        # Se houver alguém na fila prioritária, atende de lá
        if not self.fila_prior.isEmpty():
            return self.fila_prior
        # Senão, atende da fila normal
        if not self.fila_normal.isEmpty():
            return self.fila_normal
        return None

    def simular(self):
        print("\n=== INÍCIO DA SIMULAÇÃO (1 médico) ===")
        print(f"Tempo inicial: {self.tempo} min\n")

        while True:
            fila = self._proxima_fila()
            if fila is None:
                break  # ambas as filas vazias

            paciente = fila.dequeue()
            if paciente is None:
                break

            # Tempo de espera: para este modelo simples,
            # assumimos que todos chegaram antes do início,
            # então o tempo de espera é o relógio atual.
            tempo_espera = self.tempo
            print(f"-> {paciente.nome} foi chamado no minuto {self.tempo} "
                  f"(esperou {tempo_espera} min, prioritário={paciente.prioridade}). "
                  f"Tempo de atendimento: {paciente.tempo_atendimento} min.")

            # Avança o relógio pelo atendimento
            self.tempo += paciente.tempo_atendimento

            self.ordem_atendidos.append(paciente.nome)
            self.esperas.append(tempo_espera)

            print(f"   [RELÓGIO] Tempo agora: {self.tempo} min\n")

        # Estatísticas
        total = len(self.ordem_atendidos)
        media_espera = (sum(self.esperas) / total) if total > 0 else 0.0
        print("=== FIM DA SIMULAÇÃO ===")
        print("Ordem de chamada:", " → ".join(self.ordem_atendidos) if self.ordem_atendidos else "Nenhum")
        print(f"Total atendidos: {total}")
        print(f"Média de espera: {media_espera:.1f} min/paciente")
        print(f"Tempo final (último atendimento terminou em): {self.tempo} min")

        return self.ordem_atendidos, self.esperas, self.tempo


# ------------------ Demonstração para aula ------------------
if __name__ == "__main__":
    sim = HospitalSim()

    # Chegadas (poderiam vir de input, arquivo, etc.)
    # nome, prioridade, tempo_atendimento
    chegadas = [
        Paciente("Ana",    False, 5),  # normal
        Paciente("Bruno",  True,  3),  # prioritário
        Paciente("Clara",  False, 4),  # normal
        Paciente("Diego",  True,  6),  # prioritário
        Paciente("Eva",    False, 2),  # normal
        Paciente("Felipe", True,  5),  # prioritário
    ]

    print("Registrando chegadas:")
    for p in chegadas:
        sim.chegada(p)

    sim.simular()
