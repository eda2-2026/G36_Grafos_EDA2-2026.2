import pytest

from bfs import bfs, formatar_caminho
from grafo import Grafo, LocalInexistente, PassagemInexistente, criar_mapa_campus


@pytest.fixture
def campus():
    return criar_mapa_campus()


def test_mapa_tem_sete_locais_e_oito_passagens(campus):
    assert len(campus) == 7
    assert len(campus.passagens()) == 8


def test_estacionamento_ligado_ao_uac_e_ru(campus):
    assert set(campus.vizinhos("ESTACIONAMENTO")) == {"UAC", "RU"}
    assert "ESTACIONAMENTO" in campus.vizinhos("UAC")
    assert "ESTACIONAMENTO" in campus.vizinhos("RU")
    assert bfs(campus, "ESTACIONAMENTO", "LDTEA").trechos == 3


def test_passagem_vale_nos_dois_sentidos(campus):
    assert "RU" in campus.vizinhos("UAC")
    assert "UAC" in campus.vizinhos("RU")


def test_nome_sem_acento_e_minusculo(campus):
    assert campus.local("conteineres") == "CONTÊINERES"
    assert campus.local(" quadra ") == "QUADRA"


def test_local_inexistente(campus):
    with pytest.raises(LocalInexistente):
        campus.vizinhos("BIBLIOTECA")
    with pytest.raises(LocalInexistente):
        bfs(campus, "UAC", "BIBLIOTECA")


def test_passagem_duplicada_nao_repete_vizinho():
    g = Grafo()
    g.adicionar_local("A")
    g.adicionar_local("B")
    g.adicionar_passagem("A", "B")
    g.adicionar_passagem("B", "A")
    assert g.vizinhos("A") == ["B"]
    assert len(g.passagens()) == 1


def test_laco_nao_e_permitido():
    g = Grafo()
    g.adicionar_local("A")
    with pytest.raises(ValueError):
        g.adicionar_passagem("A", "A")


def test_bloquear_passagem_inexistente(campus):
    with pytest.raises(PassagemInexistente):
        campus.bloquear("UAC", "LDTEA")


def test_bloquear_e_liberar_nos_dois_sentidos(campus):
    campus.bloquear("RU", "QUADRA")
    assert "QUADRA" not in campus.vizinhos("RU")
    assert "RU" not in campus.vizinhos("QUADRA")
    assert campus.bloqueada("QUADRA", "RU")

    campus.liberar("QUADRA", "RU")
    assert "QUADRA" in campus.vizinhos("RU")
    assert not campus.bloqueada("RU", "QUADRA")


def test_caminho_entre_vizinhos(campus):
    r = bfs(campus, "UAC", "RU")
    assert r.caminho == ["UAC", "RU"]
    assert r.trechos == 1


def test_caminho_com_varios_trechos(campus):
    r = bfs(campus, "UAC", "LDTEA")
    assert r.caminho == ["UAC", "RU", "QUADRA", "LDTEA"]
    assert r.trechos == 3


def test_origem_igual_ao_destino(campus):
    r = bfs(campus, "RU", "ru")
    assert r.caminho == ["RU"]
    assert r.trechos == 0


def test_sem_caminho(campus):
    campus.bloquear("ESTACIONAMENTO", "UAC")
    campus.bloquear("ESTACIONAMENTO", "RU")
    r = bfs(campus, "UAC", "ESTACIONAMENTO")
    assert not r.encontrado
    assert r.trechos is None
    assert formatar_caminho(r) == "Nenhum caminho disponível."


def test_rota_alternativa_apos_bloqueio(campus):
    campus.bloquear("RU", "QUADRA")
    r = bfs(campus, "UAC", "LDTEA")
    assert r.caminho == ["UAC", "UED", "CONTÊINERES", "LDTEA"]
    assert r.trechos == 3


def test_bloqueio_que_isola_destino(campus):
    campus.bloquear("QUADRA", "LDTEA")
    campus.bloquear("CONTÊINERES", "LDTEA")
    assert not bfs(campus, "UAC", "LDTEA").encontrado


def test_menor_numero_de_trechos():
    g = Grafo()
    for local in "ABCDE":
        g.adicionar_local(local)
    for a, b in [("A", "B"), ("B", "C"), ("C", "D"), ("D", "E"), ("A", "E")]:
        g.adicionar_passagem(a, b)
    assert bfs(g, "A", "D").caminho == ["A", "E", "D"]


def test_ciclo_nao_repete_visitas():
    g = Grafo()
    for local in "ABCD":
        g.adicionar_local(local)
    for a, b in [("A", "B"), ("B", "C"), ("C", "A"), ("C", "D")]:
        g.adicionar_passagem(a, b)
    g.adicionar_local("X")
    r = bfs(g, "A", "X")
    assert not r.encontrado
    assert r.visitados == 4
    assert len(r.ordem_visita) == len(set(r.ordem_visita))


def test_bfs_visita_por_niveis(campus):
    campus.adicionar_local("ISOLADO")
    r = bfs(campus, "UAC", "ISOLADO")
    assert r.ordem_visita[:3] == ["UAC", "RU", "UED"]
    assert r.ordem_visita[3] == "ESTACIONAMENTO"
    assert set(r.ordem_visita[4:6]) == {"QUADRA", "CONTÊINERES"}
    assert r.ordem_visita[6] == "LDTEA"


def test_contadores_sem_caminho_examinam_todas_as_arestas(campus):
    campus.adicionar_local("ISOLADO")
    r = bfs(campus, "UAC", "ISOLADO")
    assert r.visitados == 7
    assert r.arestas_examinadas == 2 * len(campus.passagens())


def test_formatar_caminho(campus):
    texto = formatar_caminho(bfs(campus, "UAC", "LDTEA"))
    assert texto == "Caminho: UAC -> RU -> QUADRA -> LDTEA\nTotal: 3 trechos"
    assert formatar_caminho(bfs(campus, "UAC", "RU")).endswith("1 trecho")
