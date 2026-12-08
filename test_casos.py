from itertools import permutations

from bfs import bfs
from casos import caso_medio, melhor_caso, pior_caso
from grafo import criar_mapa_campus


def test_melhor_caso_visita_so_a_origem():
    _, _, r = melhor_caso(criar_mapa_campus())
    assert r.trechos == 1
    assert r.visitados == 1


def test_pior_caso_tem_maior_numero_de_arestas_examinadas():
    grafo = criar_mapa_campus()
    origem, destino, r = pior_caso(grafo)
    assert origem != destino
    assert r.encontrado
    for a, b in permutations(grafo.locais(), 2):
        assert bfs(grafo, a, b).arestas_examinadas <= r.arestas_examinadas


def test_caso_medio_fica_entre_melhor_e_pior():
    grafo = criar_mapa_campus()
    pares, visitados, arestas = caso_medio(grafo)
    assert pares == 7 * 6
    melhor = melhor_caso(grafo)[2]
    pior = pior_caso(grafo)[2]
    assert melhor.visitados <= visitados <= len(grafo)
    assert melhor.arestas_examinadas < arestas < pior.arestas_examinadas
