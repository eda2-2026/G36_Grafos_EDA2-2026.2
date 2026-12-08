import pytest

from main import main


def executar_menu(monkeypatch, capsys, entradas):
    respostas = iter(entradas)

    def ler(_):
        try:
            return next(respostas)
        except StopIteration:
            raise EOFError

    monkeypatch.setattr("builtins.input", ler)
    main()
    return capsys.readouterr().out


def test_menu_lista_locais_e_passagens(monkeypatch, capsys):
    texto = executar_menu(monkeypatch, capsys, ["1", "0"])
    assert "ESTACIONAMENTO: UAC, RU" in texto
    assert "UAC <-> RU: liberada" in texto
    assert "Encerrado." in texto


def test_menu_busca_caminho(monkeypatch, capsys):
    texto = executar_menu(monkeypatch, capsys, ["2", "uac", "ldtea", "0"])
    assert "UAC -> RU -> QUADRA -> LDTEA" in texto
    assert "Total: 3 trechos" in texto


def test_menu_bloqueia_busca_rota_alternativa_e_libera(monkeypatch, capsys):
    texto = executar_menu(monkeypatch, capsys, [
        "3", "RU", "QUADRA", "1",
        "2", "UAC", "LDTEA",
        "4", "QUADRA", "RU",
        "2", "UAC", "LDTEA", "0",
    ])
    assert "RU <-> QUADRA: bloqueada" in texto
    assert "UAC -> UED -> CONTÊINERES -> LDTEA" in texto
    assert "Passagem liberada nos dois sentidos." in texto
    assert "UAC -> RU -> QUADRA -> LDTEA" in texto


def test_menu_informa_destino_isolado_apos_bloqueios(monkeypatch, capsys):
    texto = executar_menu(monkeypatch, capsys, [
        "3", "RU", "ESTACIONAMENTO",
        "3", "UAC", "ESTACIONAMENTO", "1",
        "2", "UED", "ESTACIONAMENTO", "0",
    ])
    assert "ESTACIONAMENTO: sem conexoes disponiveis" in texto
    assert "Nenhum caminho disponível." in texto


def test_menu_origem_igual_ao_destino(monkeypatch, capsys):
    texto = executar_menu(monkeypatch, capsys, ["2", "ru", "RU", "0"])
    assert "Caminho: RU\nTotal: 0 trechos" in texto


@pytest.mark.parametrize("entradas, mensagem", [
    (["9"], "Opcao invalida."),
    (["2", "", "RU"], "Local inexistente"),
    (["2", "UAC", "DESCONHECIDO"], "Local inexistente"),
    (["3", "UAC", "LDTEA"], "Não existe passagem"),
    (["4", "UAC", "LDTEA"], "Não existe passagem"),
])
def test_menu_recupera_apos_entrada_invalida(monkeypatch, capsys, entradas, mensagem):
    texto = executar_menu(monkeypatch, capsys, entradas + ["2", "UAC", "RU", "0"])
    assert mensagem in texto
    assert "Caminho: UAC -> RU" in texto


@pytest.mark.parametrize("entradas", [[], ["2"], ["3", "UAC"], ["4", "RU"]])
def test_menu_encerra_com_fim_da_entrada(monkeypatch, capsys, entradas):
    assert "Encerrado." in executar_menu(monkeypatch, capsys, entradas)


def test_menu_encerra_com_ctrl_c(monkeypatch, capsys):
    def interromper(_):
        raise KeyboardInterrupt

    monkeypatch.setattr("builtins.input", interromper)
    main()
    assert "Encerrado." in capsys.readouterr().out
