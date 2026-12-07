from casos import caso_medio, melhor_caso, pior_caso
from grafo import criar_mapa_campus


def test_melhor_caso_visita_so_a_origem():
    _, _, r = melhor_caso(criar_mapa_campus())
    assert r.trechos == 1
    assert r.visitados == 1


def test_pior_caso_percorre_o_componente_inteiro():
    grafo = criar_mapa_campus()
    _, destino, r = pior_caso(grafo)
    assert destino == "ESTACIONAMENTO"
    assert not r.encontrado
    assert r.arestas_examinadas == 2 * len(grafo.passagens())


def test_caso_medio_fica_entre_melhor_e_pior():
    grafo = criar_mapa_campus()
    pares, visitados, arestas = caso_medio(grafo)
    assert pares == 7 * 6
    assert 1 < visitados < 6
    assert 1 < arestas < 12
