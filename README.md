# Simulação de War Room com Grafos — Cobertura de Vértices (Vertex Cover)

Projeto da disciplina de Estruturas de Dados.

## Objetivo

Implementar um sistema que:

- representa uma rede como grafo não direcionado;
- lê vértices e arestas via entrada dinâmica;
- determina uma solução para o problema de Cobertura de Vértices (Vertex Cover);
- exibe os vértices escolhidos, o tamanho da cobertura e um resumo de complexidade.

## Requisitos

- Python 3.10+ instalado

## Como executar (Windows)

No PowerShell, dentro da pasta do projeto:

```powershell
python main.py
```

## Formato de entrada

O programa pergunta os valores nesta ordem:

1. Quantidade de vértices (n)
2. Rótulos dos vértices (n linhas)
3. Quantidade de arestas (m)
4. Arestas (m linhas), no formato: `u v` (usando os rótulos informados)

Observações:

- O grafo é não direcionado.
- Arestas duplicadas são removidas automaticamente.
- Laços (ex: `A A`) não são permitidos.

## Exemplo

Entrada:

```
4
A
B
C
D
4
A B
B C
C D
A D
```

Saída (exemplo):

- Lista as arestas lidas no formato `X -- Y`
- Mostra o método utilizado (exato ou aproximação)
- Exibe os vértices escolhidos e o tamanho da cobertura


