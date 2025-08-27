class EditorTexto:
    def __init__(self):
        self.texto = ""
        self.undo_stack = []  # pilha de ações para desfazer
        self.redo_stack = []  # pilha de ações para refazer

    def _mostrar_pilhas(self):
        print(f"   Texto atual: '{self.texto}'")
        print(f"   Pilha UNDO: {self.undo_stack}")
        print(f"   Pilha REDO: {self.redo_stack}")
        print("-" * 50)

    # ---- Ações do usuário ----
    def escrever(self, s):
        if not s:
            return
        self.texto += s
        self.undo_stack.append(("delete_tail", len(s)))
        self.redo_stack.clear()
        print(f"[ACAO] Escrever '{s}'")
        self._mostrar_pilhas()

    def deletar(self, n):
        n = min(n, len(self.texto))
        if n <= 0:
            return
        removido = self.texto[-n:]
        self.texto = self.texto[:-n]
        self.undo_stack.append(("write_tail", removido))
        self.redo_stack.clear()
        print(f"[ACAO] Deletar {n} caracteres ('{removido}')")
        self._mostrar_pilhas()

    def substituir(self, s):
        antigo = self.texto
        self.texto = s
        self.undo_stack.append(("replace_all", antigo))
        self.redo_stack.clear()
        print(f"[ACAO] Substituir texto por '{s}'")
        self._mostrar_pilhas()

    # ---- Undo ----
    def undo(self):
        if not self.undo_stack:
            print("[UNDO] Nada para desfazer.")
            return
        op, data = self.undo_stack.pop()
        print(f"[UNDO] Desfazendo {op}...")

        if op == "delete_tail":
            n = min(data, len(self.texto))
            removido = self.texto[-n:]
            self.texto = self.texto[:-n]
            self.redo_stack.append(("write_tail", removido))

        elif op == "write_tail":
            self.texto += data
            self.redo_stack.append(("delete_tail", len(data)))

        elif op == "replace_all":
            atual = self.texto
            self.texto = data
            self.redo_stack.append(("replace_all", atual))

        self._mostrar_pilhas()

    # ---- Redo ----
    def redo(self):
        if not self.redo_stack:
            print("[REDO] Nada para refazer.")
            return
        op, data = self.redo_stack.pop()
        print(f"[REDO] Refazendo {op}...")

        if op == "write_tail":
            self.texto += data
            self.undo_stack.append(("delete_tail", len(data)))

        elif op == "delete_tail":
            n = min(data, len(self.texto))
            removido = self.texto[-n:]
            self.texto = self.texto[:-n]
            self.undo_stack.append(("write_tail", removido))

        elif op == "replace_all":
            antigo = self.texto
            self.texto = data
            self.undo_stack.append(("replace_all", antigo))

        self._mostrar_pilhas()

    def __str__(self):
        return self.texto

if __name__ == "__main__":
    ed = EditorTexto()

    ed.escrever("Ola")
    ed.escrever(", mundo!")
    ed.deletar(7)          
    ed.substituir("Oi!")

    ed.undo()
    ed.undo()
    ed.undo()

    ed.redo()
    ed.redo()
