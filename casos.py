from itertools import permutations

from bfs import bfs
from grafo import criar_mapa_campus


def melhor_caso(grafo):
    origem = grafo.locais()[0]
    destino = grafo.vizinhos(origem)[0]
    return origem, destino, bfs(grafo, origem, destino)


def pior_caso(grafo):
    pior = None
    for origem, destino in permutations(grafo.locais(), 2):
        r = bfs(grafo, origem, destino)
        if pior is None or r.arestas_examinadas > pior[2].arestas_examinadas:
            pior = (origem, destino, r)
    return pior


def caso_medio(grafo):
    pares = list(permutations(grafo.locais(), 2))
    resultados = [bfs(grafo, a, b) for a, b in pares]
    visitados = sum(r.visitados for r in resultados) / len(pares)
    arestas = sum(r.arestas_examinadas for r in resultados) / len(pares)
    return len(pares), visitados, arestas


def main():
    grafo = criar_mapa_campus()
    v, e = len(grafo), len(grafo.passagens())
    print(f"Mapa do campus: V = {v} locais, E = {e} passagens\n")

    origem, destino, r = melhor_caso(grafo)
    print(f"Melhor caso entre locais distintos: {origem} -> {destino} (destino vizinho da origem)")
    print(f"  visitados: {r.visitados}, arestas examinadas: {r.arestas_examinadas}\n")

    pares, visitados, arestas = caso_medio(grafo)
    print(f"Caso médio: {pares} pares origem/destino")
    print(f"  visitados: {visitados:.2f}, arestas examinadas: {arestas:.2f}\n")

    origem, destino, r = pior_caso(grafo)
    situacao = "sem caminho" if not r.encontrado else f"{r.trechos} trechos"
    print(f"Pior caso observado no mapa: {origem} -> {destino} ({situacao})")
    print(f"  visitados: {r.visitados}, arestas examinadas: {r.arestas_examinadas}")
    print("  Limite de tempo da BFS: O(V + E).")
    print("  Uma busca sem caminho percorre todo o componente da origem;")
    print("  cada passagem disponivel desse componente e examinada nos dois sentidos.")


if __name__ == "__main__":
    main()
