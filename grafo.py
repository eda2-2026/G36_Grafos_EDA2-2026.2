import unicodedata


class LocalInexistente(ValueError):
    pass


class PassagemInexistente(ValueError):
    pass


def _chave(nome):
    sem_acento = unicodedata.normalize("NFKD", nome.strip())
    sem_acento = "".join(c for c in sem_acento if not unicodedata.combining(c))
    return sem_acento.upper()


class Grafo:
    """Grafo não direcionado e não ponderado em lista de adjacência."""

    def __init__(self):
        self._adjacencia = {}
        self._nomes = {}
        self._bloqueadas = set()

    def adicionar_local(self, nome):
        chave = _chave(nome)
        if not chave:
            raise ValueError("Nome de local vazio.")
        if chave not in self._adjacencia:
            self._adjacencia[chave] = []
            self._nomes[chave] = nome.strip().upper()
        return self._nomes[chave]

    def adicionar_passagem(self, a, b):
        a, b = self.local(a), self.local(b)
        if a == b:
            raise ValueError("Uma passagem liga dois locais diferentes.")
        ka, kb = _chave(a), _chave(b)
        if kb not in self._adjacencia[ka]:
            self._adjacencia[ka].append(kb)
            self._adjacencia[kb].append(ka)

    def local(self, nome):
        chave = _chave(nome)
        if chave not in self._adjacencia:
            raise LocalInexistente(f"Local inexistente: {nome}")
        return self._nomes[chave]

    def existe_local(self, nome):
        return _chave(nome) in self._adjacencia

    def locais(self):
        return list(self._nomes.values())

    def existe_passagem(self, a, b):
        ka, kb = _chave(self.local(a)), _chave(self.local(b))
        return kb in self._adjacencia[ka]

    def bloquear(self, a, b):
        self._bloqueadas.add(self._aresta(a, b))

    def liberar(self, a, b):
        self._bloqueadas.discard(self._aresta(a, b))

    def bloqueada(self, a, b):
        return self._aresta(a, b) in self._bloqueadas

    def vizinhos(self, nome):
        k = _chave(self.local(nome))
        return [
            self._nomes[v]
            for v in self._adjacencia[k]
            if frozenset((k, v)) not in self._bloqueadas
        ]

    def passagens(self):
        vistas = set()
        lista = []
        for k, vizinhos in self._adjacencia.items():
            for v in vizinhos:
                aresta = frozenset((k, v))
                if aresta not in vistas:
                    vistas.add(aresta)
                    lista.append((self._nomes[k], self._nomes[v], aresta in self._bloqueadas))
        return lista

    def _aresta(self, a, b):
        if not self.existe_passagem(a, b):
            raise PassagemInexistente(f"Não existe passagem entre {a} e {b}.")
        return frozenset((_chave(a), _chave(b)))

    def __len__(self):
        return len(self._adjacencia)


LOCAIS_CAMPUS = ["UAC", "UED", "RU", "Quadra", "Contêineres", "LDTEA", "Estacionamento"]

PASSAGENS_CAMPUS = [
    ("UAC", "RU"),
    ("UAC", "UED"),
    ("RU", "Quadra"),
    ("Quadra", "LDTEA"),
    ("UED", "Contêineres"),
    ("Contêineres", "LDTEA"),
    ("Estacionamento", "UAC"),
    ("Estacionamento", "RU"),
]


def criar_mapa_campus():
    grafo = Grafo()
    for local in LOCAIS_CAMPUS:
        grafo.adicionar_local(local)
    for a, b in PASSAGENS_CAMPUS:
        grafo.adicionar_passagem(a, b)
    return grafo
