from bfs import bfs, formatar_caminho
from dfs import analisar_criticos, formatar_criticos
from grafo import criar_mapa_campus


MENU = """
=== CampusRotas ===
1 - Listar locais e conexoes
2 - Buscar caminho
3 - Bloquear passagem
4 - Liberar passagem
5 - Passagens e locais criticos (DFS)
0 - Sair
"""


def listar(grafo):
    print("\nLocais e conexoes disponiveis:")
    for local in grafo.locais():
        vizinhos = ", ".join(grafo.vizinhos(local)) or "sem conexoes disponiveis"
        print(f"{local}: {vizinhos}")

    print("\nPassagens (nos dois sentidos):")
    for a, b, bloqueada in grafo.passagens():
        estado = "bloqueada" if bloqueada else "liberada"
        print(f"{a} <-> {b}: {estado}")


def buscar(grafo):
    origem = input("Origem: ").strip()
    destino = input("Destino: ").strip()
    resultado = bfs(grafo, origem, destino)
    print(formatar_caminho(resultado))
    print(f"Vertices processados: {resultado.visitados}")
    print(f"Entradas de adjacencia examinadas: {resultado.arestas_examinadas}")


def bloquear(grafo):
    a = input("Primeiro local: ").strip()
    b = input("Segundo local: ").strip()
    grafo.bloquear(a, b)
    print("Passagem bloqueada nos dois sentidos.")


def liberar(grafo):
    a = input("Primeiro local: ").strip()
    b = input("Segundo local: ").strip()
    grafo.liberar(a, b)
    print("Passagem liberada nos dois sentidos.")


def criticos(grafo):
    resultado = analisar_criticos(grafo)
    print(formatar_criticos(resultado))
    print(f"Vertices visitados: {resultado.visitados}")
    print(f"Entradas de adjacencia examinadas: {resultado.arestas_examinadas}")


ACOES = {"1": listar, "2": buscar, "3": bloquear, "4": liberar, "5": criticos}


def main():
    grafo = criar_mapa_campus()
    try:
        while True:
            print(MENU)
            opcao = input("Opcao: ").strip()
            if opcao == "0":
                print("Encerrado.")
                return

            acao = ACOES.get(opcao)
            if acao is None:
                print("Opcao invalida.")
                continue

            try:
                acao(grafo)
            except ValueError as erro:
                print(f"Erro: {erro}")
    except (EOFError, KeyboardInterrupt):
        print("\nEncerrado.")


if __name__ == "__main__":
    main()
