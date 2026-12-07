from collections import deque
from dataclasses import dataclass, field


@dataclass
class ResultadoBusca:
    caminho: list | None
    visitados: int = 0
    arestas_examinadas: int = 0
    ordem_visita: list = field(default_factory=list)

    @property
    def encontrado(self):
        return self.caminho is not None

    @property
    def trechos(self):
        return len(self.caminho) - 1 if self.caminho else None


def bfs(grafo, origem, destino):
    origem = grafo.local(origem)
    destino = grafo.local(destino)
    resultado = ResultadoBusca(caminho=None)

    if origem == destino:
        resultado.caminho = [origem]
        resultado.visitados = 1
        resultado.ordem_visita = [origem]
        return resultado

    predecessor = {origem: None}
    fila = deque([origem])

    while fila:
        atual = fila.popleft()
        resultado.visitados += 1
        resultado.ordem_visita.append(atual)

        for vizinho in grafo.vizinhos(atual):
            resultado.arestas_examinadas += 1
            if vizinho in predecessor:
                continue
            predecessor[vizinho] = atual
            if vizinho == destino:
                resultado.caminho = reconstruir_caminho(predecessor, destino)
                return resultado
            fila.append(vizinho)

    return resultado


def reconstruir_caminho(predecessor, destino):
    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = predecessor[atual]
    caminho.reverse()
    return caminho


def formatar_caminho(resultado):
    if not resultado.encontrado:
        return "Nenhum caminho disponível."
    trecho = "trecho" if resultado.trechos == 1 else "trechos"
    return f"Caminho: {' -> '.join(resultado.caminho)}\nTotal: {resultado.trechos} {trecho}"
