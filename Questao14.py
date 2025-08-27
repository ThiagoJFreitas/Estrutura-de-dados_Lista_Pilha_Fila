def ordenar_alunos(lista_alunos):
    print(f"Lista original: {lista_alunos}")
    lista_alunos.sort()  # ordena in-place (alfabética padrão)
    print(f"Lista ordenada: {lista_alunos}")
    return lista_alunos


# Exemplo
alunos = ["Carla", "Ana", "Bruno", "Diego", "Eva"]
ordenar_alunos(alunos)


def ordenar_alunos_bubble(lista_alunos):
    n = len(lista_alunos)
    print(f"Lista original: {lista_alunos}")

    for i in range(n-1):
        for j in range(n-1-i):
            if lista_alunos[j] > lista_alunos[j+1]:
                # troca
                lista_alunos[j], lista_alunos[j+1] = lista_alunos[j+1], lista_alunos[j]
                print(f"Troca: {lista_alunos[j]} <-> {lista_alunos[j+1]} | Lista agora: {lista_alunos}")

    print(f"Lista ordenada: {lista_alunos}")
    return lista_alunos


# Exemplo
alunos = ["Carla", "Ana", "Bruno", "Diego", "Eva"]
ordenar_alunos_bubble(alunos)
