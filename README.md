# G36_Grafos_EDA2-2026.2 — CampusRotas

Projeto de Estrutura de Dados e Algoritmos 2 (EDA2): sistema de linha de comando em Python para consultar caminhos entre locais do campus UnB Gama, utilizando **busca em largura (BFS)** e **busca em profundidade (DFS)**.

## Vídeo de apresentação

[Assistir à apresentação](https://drive.google.com/file/d/1AANVkAhqT4SMoDif-6hvz07TdhFhQ6IF/view?usp=sharing)

## Alunos

| Matrícula | Nome |
| --- | --- |
| 231011328 | Felipe de Aquino Campelo |
| 232000688 | Arthur Palhares Ferreira Silva |

## Objetivo

Representar locais e passagens do campus como um grafo e aplicar BFS para encontrar um caminho com a menor quantidade de trechos entre uma origem e um destino. O sistema permite bloquear e liberar passagens, simulando mudanças na circulação e permitindo consultar rotas alternativas. A DFS aponta as passagens e os locais críticos: aqueles que, se bloqueados, dividem o campus.

## Estado do projeto

O projeto possui menu interativo, grafo do campus, BFS com reconstrução do caminho, bloqueio e liberação de passagens, DFS para passagens e locais críticos, exemplos de análise de casos e testes automatizados.

## Mapa de referência

O mapa inicial considera sete locais: UAC, UED, RU, quadra, contêineres, LDTEA e estacionamento.

```text
             ESTACIONAMENTO
             /          \
       UAC -------------- RU
        |                   \
        |                    QUADRA
        |                       \
       UED -------- CONTÊINERES -- LDTEA
```

O desenho é um esquema simplificado baseado na descrição dos integrantes, sem escala e sem orientação geográfica precisa. O RU fica acima dos contêineres no esquema, enquanto a quadra e o LDTEA ficam na diagonal em relação ao RU. O estacionamento possui passagens para o UAC e para o RU. O mapa cadastrado possui sete vértices e oito arestas e, inicialmente, todos os locais são alcançáveis entre si.

As conexões cadastradas são:

| Origem | Destino |
| --- | --- |
| UAC | RU |
| UAC | UED |
| RU | Quadra |
| Quadra | LDTEA |
| UED | Contêineres |
| Contêineres | LDTEA |
| Estacionamento | UAC |
| Estacionamento | RU |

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

## Busca em profundidade (DFS)

A DFS explora o grafo indo o mais fundo possível por um caminho antes de voltar. Cada local recebe um **tempo de descoberta**, na ordem em que é visitado, e um valor **low**: o menor tempo de descoberta que ele alcança descendo pela árvore da DFS e usando no máximo uma passagem de volta para um local já visitado.

Com esses dois valores, uma única DFS encontra:

- **Passagens críticas (pontes):** a passagem `u - v` da árvore é crítica quando `low[v] > descoberta[u]`, ou seja, nada abaixo de `v` volta para `u` ou para antes dele. Bloqueá-la isola uma parte do campus.
- **Locais críticos (pontos de articulação):** a raiz da DFS é crítica se tem dois ou mais filhos; outro local `u` é crítico se algum filho `v` tem `low[v] >= descoberta[u]`. Sem ele, o campus se divide.
- **Partes do campus (componentes conexos):** cada nova DFS iniciada num local ainda não visitado encontra uma parte separada.

A análise considera apenas as passagens liberadas. No mapa inicial nenhuma passagem é crítica, porque todas fazem parte de algum ciclo. Ao bloquear RU–Quadra, a rota que sobra até a quadra fica frágil: UAC–UED, UED–Contêineres, Contêineres–LDTEA e LDTEA–Quadra passam a ser críticas, assim como os locais UAC, UED, Contêineres e LDTEA.

A DFS visita cada local uma vez e examina cada passagem nos dois sentidos: tempo **O(V + E)** e memória auxiliar **O(V)**.

## Funcionalidades

- Listar os locais e suas conexões disponíveis.
- Consultar um caminho entre origem e destino usando BFS.
- Exibir o caminho encontrado e a quantidade de trechos.
- Informar quando não houver caminho disponível.
- Bloquear e liberar passagens existentes.
- Mostrar as passagens e os locais críticos e em quantas partes o campus está dividido, usando DFS.
- Validar locais informados e tratar origem igual ao destino como um caminho de zero trechos.
- Aceitar nomes com letras maiúsculas ou minúsculas, com ou sem acentos.
- Mostrar a quantidade de vértices processados e entradas de adjacência examinadas na busca.

O mapa inicial é definido em `grafo.py`. Os bloqueios valem apenas durante a execução atual: ao reabrir o programa, todas as passagens começam liberadas. O sistema não utiliza arquivos de dados ou interface gráfica.

## Exemplo de uso

Menu:

```text
=== CampusRotas ===
1 - Listar locais e conexoes
2 - Buscar caminho
3 - Bloquear passagem
4 - Liberar passagem
5 - Passagens e locais criticos (DFS)
0 - Sair
```

Exemplo de consulta no grafo cadastrado:

```text
Origem: UAC
Destino: LDTEA

Caminho: UAC -> RU -> QUADRA -> LDTEA
Total: 3 trechos
```

Também existe o caminho `UAC -> UED -> CONTÊINERES -> LDTEA`, com três trechos. Ambos são resultados válidos para a BFS. Se a passagem entre RU e quadra for bloqueada, a primeira opção deixa de estar disponível e a busca poderá retornar a rota pelos contêineres.

Exemplo da opção 5 depois de bloquear RU–Quadra:

```text
Todos os locais estão conectados.
Passagens críticas (bloquear isola uma parte do campus):
  LDTEA <-> QUADRA
  CONTÊINERES <-> LDTEA
  UED <-> CONTÊINERES
  UAC <-> UED
Locais críticos (sem eles o campus se divide): UAC, UED, CONTÊINERES, LDTEA
```

## Estrutura do projeto

```text
grafo.py          locais, conexões e bloqueios
bfs.py            busca em largura e reconstrução do caminho
dfs.py            busca em profundidade: passagens e locais críticos
main.py           menu de linha de comando
casos.py          análise de melhor, médio e pior caso observado
test_grafo.py     testes do grafo e da BFS
test_casos.py     testes da análise dos casos
test_dfs.py       testes das passagens e locais críticos
test_main.py      testes dos fluxos do menu
requirements.txt  dependências de desenvolvimento
README.md         proposta e instruções do projeto
```

A estrutura do grafo, a BFS e a DFS são implementadas no projeto. A fila utiliza `collections.deque`, da biblioteca padrão do Python. Não é utilizada uma biblioteca pronta de algoritmos de grafos.

## Como executar

Requisito: Python 3.11 ou superior. Na pasta do projeto, execute:

```bash
python3 -m pip install -r requirements.txt
python3 main.py
```

O programa usa apenas a biblioteca padrão do Python. A dependência `pytest`, listada em `requirements.txt`, é necessária somente para executar os testes:

```bash
python3 -m pytest
```

Em ambientes em que o interpretador é chamado de `python`, substitua `python3` por `python`.

Use a opção `0` para sair. `Ctrl+C` ou o fim da entrada também encerram o programa sem exibir uma pilha de erro.

## Análise dos casos

```bash
python3 casos.py
```

O script utiliza o mapa inicial, com todas as passagens liberadas, e apresenta:

- Melhor caso entre locais distintos: destino no primeiro vizinho examinado da origem.
- Caso médio experimental: média dos contadores para os 42 pares ordenados de locais distintos do mapa.
- Pior caso observado: o par que exige mais entradas de adjacência examinadas nesse mapa e nessa ordem de vizinhos.

Essa média descreve o mapa cadastrado com todos os pares igualmente considerados; não representa uma análise probabilística para qualquer grafo. O pior caso observado também depende do mapa e da ordem dos vizinhos. O limite geral de tempo da BFS permanece O(V + E). Origem igual ao destino é tratada diretamente, com zero trechos.

O contador `visitados` registra os vértices retirados da fila para processamento. O destino é detectado ao ser descoberto e pode fazer parte do caminho sem entrar nesse contador. Na consulta com origem igual ao destino, o contador é definido como 1. O contador `arestas_examinadas` registra entradas de adjacência percorridas; uma passagem não direcionada pode ser examinada nos dois sentidos. Passagens bloqueadas não entram na lista de vizinhos disponíveis.

## Testes automatizados

- Caminho entre locais vizinhos e entre locais separados por vários trechos.
- Retorno de um caminho com a menor quantidade de trechos.
- Origem igual ao destino.
- Locais inexistentes e destino sem caminho disponível.
- Grafo com ciclos, sem repetir visitas indefinidamente.
- Bloqueio e liberação de passagens nos dois sentidos.
- Consulta de rota alternativa após um bloqueio.
- Conexões do estacionamento com o UAC e o RU.
- Passagens e locais críticos em ciclos, caminhos em linha e após bloqueios, e divisão do campus em partes.
- Fluxos do menu, recuperação após entradas inválidas e encerramento por interrupção ou fim da entrada.

## Limitações

O CampusRotas é uma aplicação didática baseada em uma representação simplificada do campus. Não considera distâncias reais, acessibilidade, horários de acesso ou condições atualizadas das passagens. O resultado expressa a menor quantidade de trechos no grafo cadastrado.
