from dataclasses import dataclass, field


@dataclass
class ResultadoCriticos:
    pontes: list = field(default_factory=list)
    articulacoes: list = field(default_factory=list)
    componentes: list = field(default_factory=list)
    visitados: int = 0
    arestas_examinadas: int = 0


def analisar_criticos(grafo):
    """DFS com tempo de descoberta e low-link: pontes, articulações e componentes."""
    r = ResultadoCriticos()
    descoberta = {}
    low = {}
    tempo = [0]
    articulacoes = set()

    def dfs(u, pai, componente):
        tempo[0] += 1
        descoberta[u] = low[u] = tempo[0]
        r.visitados += 1
        componente.append(u)
        filhos = 0

        for v in grafo.vizinhos(u):
            r.arestas_examinadas += 1
            if v not in descoberta:
                filhos += 1
                dfs(v, u, componente)
                low[u] = min(low[u], low[v])
                if low[v] > descoberta[u]:
                    r.pontes.append((u, v))
                if pai is not None and low[v] >= descoberta[u]:
                    articulacoes.add(u)
            elif v != pai:
                low[u] = min(low[u], descoberta[v])

        if pai is None and filhos > 1:
            articulacoes.add(u)

    for local in grafo.locais():
        if local not in descoberta:
            componente = []
            dfs(local, None, componente)
            r.componentes.append(componente)

    r.articulacoes = [local for local in grafo.locais() if local in articulacoes]
    return r


def formatar_criticos(r):
    linhas = []
    if len(r.componentes) == 1:
        linhas.append("Todos os locais estão conectados.")
    else:
        linhas.append(f"O campus está dividido em {len(r.componentes)} partes:")
        linhas += [f"  {', '.join(c)}" for c in r.componentes]

    if r.pontes:
        linhas.append("Passagens críticas (bloquear isola uma parte do campus):")
        linhas += [f"  {a} <-> {b}" for a, b in r.pontes]
    else:
        linhas.append("Nenhuma passagem crítica: toda passagem tem rota alternativa.")

    if r.articulacoes:
        linhas.append(f"Locais críticos (sem eles o campus se divide): {', '.join(r.articulacoes)}")
    else:
        linhas.append("Nenhum local crítico.")
    return "\n".join(linhas)
