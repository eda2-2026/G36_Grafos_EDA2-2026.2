import pytest

from dfs import analisar_criticos, formatar_criticos
from grafo import Grafo, criar_mapa_campus


def montar(locais, passagens):
    g = Grafo()
    for local in locais:
        g.adicionar_local(local)
    for a, b in passagens:
        g.adicionar_passagem(a, b)
    return g


def pares(pontes):
    return {frozenset(p) for p in pontes}


@pytest.fixture
def campus():
    return criar_mapa_campus()


def test_mapa_inicial_nao_tem_criticos(campus):
    r = analisar_criticos(campus)
    assert r.pontes == []
    assert r.articulacoes == []
    assert len(r.componentes) == 1


def test_bloqueio_cria_passagens_e_locais_criticos(campus):
    campus.bloquear("RU", "QUADRA")
    r = analisar_criticos(campus)
    assert pares(r.pontes) == pares([
        ("UAC", "UED"), ("UED", "CONTÊINERES"),
        ("CONTÊINERES", "LDTEA"), ("LDTEA", "QUADRA"),
    ])
    assert r.articulacoes == ["UAC", "UED", "CONTÊINERES", "LDTEA"]


def test_bloqueios_dividem_o_campus(campus):
    campus.bloquear("RU", "QUADRA")
    campus.bloquear("UED", "CONTÊINERES")
    r = analisar_criticos(campus)
    assert len(r.componentes) == 2
    assert {frozenset(c) for c in r.componentes} == {
        frozenset({"UAC", "UED", "RU", "ESTACIONAMENTO"}),
        frozenset({"QUADRA", "CONTÊINERES", "LDTEA"}),
    }


def test_caminho_em_linha_toda_passagem_e_critica():
    g = montar("ABCD", [("A", "B"), ("B", "C"), ("C", "D")])
    r = analisar_criticos(g)
    assert pares(r.pontes) == pares([("A", "B"), ("B", "C"), ("C", "D")])
    assert r.articulacoes == ["B", "C"]


def test_ciclo_nao_tem_criticos():
    g = montar("ABCD", [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")])
    r = analisar_criticos(g)
    assert r.pontes == []
    assert r.articulacoes == []


def test_raiz_com_dois_filhos_e_articulacao():
    g = montar("ABC", [("A", "B"), ("A", "C")])
    r = analisar_criticos(g)
    assert r.articulacoes == ["A"]


def test_dois_ciclos_ligados_por_ponte():
    g = montar("ABCDEF", [
        ("A", "B"), ("B", "C"), ("C", "A"),
        ("C", "D"),
        ("D", "E"), ("E", "F"), ("F", "D"),
    ])
    r = analisar_criticos(g)
    assert pares(r.pontes) == pares([("C", "D")])
    assert r.articulacoes == ["C", "D"]


def test_contadores_visitam_tudo_uma_vez(campus):
    r = analisar_criticos(campus)
    assert r.visitados == len(campus)
    assert r.arestas_examinadas == 2 * len(campus.passagens())


def test_formatar(campus):
    assert "Nenhuma passagem crítica" in formatar_criticos(analisar_criticos(campus))
    campus.bloquear("RU", "QUADRA")
    texto = formatar_criticos(analisar_criticos(campus))
    assert "Passagens críticas" in texto
    assert "Locais críticos" in texto
