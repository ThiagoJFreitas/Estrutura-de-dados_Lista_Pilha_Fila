import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

class ToDoList:
    def __init__(self):
        self.tarefas = []

    def adicionar(self, tarefa):
        """Adiciona uma nova tarefa à lista"""
        self.tarefas.append(tarefa)
        print(f"[ADICIONAR] Tarefa '{tarefa}' foi adicionada.")

    def remover(self, indice):
        """Remove uma tarefa pelo índice"""
        if 0 <= indice < len(self.tarefas):
            removida = self.tarefas.pop(indice)
            print(f"[REMOVER] Tarefa '{removida}' foi removida.")
            return True
        else:
            print(f"[REMOVER] Índice {indice} inválido.")
            return False

    def listar(self):
        """Mostra todas as tarefas"""
        if not self.tarefas:
            print("Lista de tarefas está vazia.")
        else:
            print("\n=== SUAS TAREFAS ===")
            for i, t in enumerate(self.tarefas):
                print(f"{i}. {t}")
            print("====================\n")


# ------------------ Programa interativo ------------------
if __name__ == "__main__":
    todo = ToDoList()

    while True:
        print("Menu: [1] Adicionar | [2] Remover | [3] Listar | [0] Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            tarefa = input("Digite a nova tarefa: ")
            todo.adicionar(tarefa)

        elif opcao == "2":
            todo.listar()
            indice = int(input("Digite o índice da tarefa a remover: "))
            todo.remover(indice)

        elif opcao == "3":
            todo.listar()

        elif opcao == "0":
            print("Saindo do programa. Até logo!")
            break

        else:
            print("Opção inválida, tente novamente.")
