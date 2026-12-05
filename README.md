# G36_Grafos_EDA2-2026.2 — CampusRotas

Projeto de Estrutura de Dados e Algoritmos 2 (EDA2): sistema de linha de comando em Python para consultar caminhos entre locais do campus UnB Gama, utilizando **busca em largura (BFS)**.

## Alunos

| Matrícula | Nome |
| --- | --- |
| 231011328 | Felipe de Aquino Campelo |
| 232000688 | Arthur Palhares Ferreira Silva |

## Objetivo

Representar locais e passagens do campus como um grafo e aplicar BFS para encontrar um caminho com a menor quantidade de trechos entre uma origem e um destino. O sistema também permitirá bloquear e liberar passagens, simulando mudanças na circulação e permitindo consultar rotas alternativas.

## Estado do projeto

O projeto está na etapa de definição da proposta. As funcionalidades, a estrutura de arquivos e os comandos abaixo descrevem a implementação planejada; o programa ainda não está disponível para execução.

## Mapa de referência

O mapa inicial considera sete locais: UAC, UED, RU, quadra, contêineres, LDTEA e estacionamento.

```text
             ESTACIONAMENTO

       UAC -------------- RU
        |                   \
        |                    QUADRA
        |                       \
       UED -------- CONTÊINERES -- LDTEA
```

O desenho é um esquema simplificado baseado na descrição dos integrantes, sem escala e sem orientação geográfica precisa. O RU fica acima dos contêineres no esquema, enquanto a quadra e o LDTEA ficam na diagonal em relação ao RU. As passagens deverão ser verificadas pelos integrantes antes do cadastro definitivo. As conexões do estacionamento ainda precisam ser confirmadas; sua posição no desenho não implica uma conexão com os demais locais.

As conexões iniciais propostas são:

| Origem | Destino |
| --- | --- |
| UAC | RU |
| UAC | UED |
| RU | Quadra |
| Quadra | LDTEA |
| UED | Contêineres |
| Contêineres | LDTEA |

## Modelagem do grafo

- **Vértices:** locais do campus.
- **Arestas:** passagens entre os locais.
- **Grafo não direcionado:** cada passagem pode ser percorrida nos dois sentidos.
- **Grafo não ponderado:** cada passagem representa um trecho, sem peso de distância ou tempo.
- **Lista de adjacência:** cada local armazena seus vizinhos.

Bloquear uma passagem impede sua utilização nos dois sentidos. Liberá-la permite seu uso novamente.

## Busca em largura (BFS)

A BFS explora o grafo por níveis, usando uma fila. Primeiro visita os vizinhos da origem, depois os locais alcançáveis em dois trechos, e assim por diante.

Cada vértice é marcado ao ser descoberto para evitar visitas repetidas. O algoritmo registra o predecessor de cada vértice, permitindo reconstruir o caminho quando encontra o destino.

Em um grafo não ponderado, a BFS encontra um caminho com o **menor número de arestas**. Isso não garante a menor distância em metros nem o menor tempo de caminhada. Havendo empate, o caminho retornado depende da ordem de visita dos vizinhos.

Com lista de adjacência, a busca tem complexidade de tempo **O(V + E)** e memória auxiliar **O(V)**, sendo `V` o número de vértices e `E` o número de arestas.

## Funcionalidades planejadas

- Listar os locais e suas conexões disponíveis.
- Consultar um caminho entre origem e destino usando BFS.
- Exibir o caminho encontrado e a quantidade de trechos.
- Informar quando não houver caminho disponível.
- Bloquear e liberar passagens existentes.
- Validar locais informados e tratar origem igual ao destino como um caminho de zero trechos.

O mapa inicial será definido no código. Persistência de alterações e interface gráfica ficam fora do escopo inicial.

## Exemplo de uso

Menu planejado:

```text
=== CampusRotas ===
1 - Listar locais e conexões
2 - Buscar caminho
3 - Bloquear passagem
4 - Liberar passagem
0 - Sair
```

Exemplo de consulta no grafo proposto:

```text
Origem: UAC
Destino: LDTEA

Caminho: UAC -> RU -> QUADRA -> LDTEA
Total: 3 trechos
```

Também existe o caminho `UAC -> UED -> CONTÊINERES -> LDTEA`, com três trechos. Ambos são resultados válidos para a BFS. Se a passagem entre RU e quadra for bloqueada, a primeira opção deixa de estar disponível e a busca poderá retornar a rota pelos contêineres.

## Estrutura planejada

```text
grafo.py          locais, conexões e bloqueios
bfs.py            busca em largura e reconstrução do caminho
main.py           menu de linha de comando
test_grafo.py     testes do grafo e da BFS
requirements.txt  dependências de desenvolvimento
README.md         proposta e instruções do projeto
```

A estrutura do grafo e a BFS serão implementadas pelos integrantes. A fila poderá utilizar `collections.deque`, da biblioteca padrão do Python.

## Execução prevista

Requisito planejado: Python 3.11 ou superior. Os comandos abaixo estarão disponíveis após a implementação dos respectivos arquivos.

```bash
python3 -m pip install -r requirements.txt
python3 main.py
```

Para executar os testes, será utilizado `pytest`:

```bash
python3 -m pytest
```

Em ambientes em que o interpretador é chamado de `python`, substitua `python3` por `python`.

## Testes planejados

- Caminho entre locais vizinhos e entre locais separados por vários trechos.
- Retorno de um caminho com a menor quantidade de trechos.
- Origem igual ao destino.
- Locais inexistentes e destino sem caminho disponível.
- Grafo com ciclos, sem repetir visitas indefinidamente.
- Bloqueio e liberação de passagens nos dois sentidos.
- Consulta de rota alternativa após um bloqueio.

## Limitações

O CampusRotas é uma aplicação didática baseada em uma representação simplificada do campus. Não considera distâncias reais, acessibilidade, horários de acesso ou condições atualizadas das passagens. O resultado expressa a menor quantidade de trechos no grafo cadastrado.
