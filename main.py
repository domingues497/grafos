from __future__ import annotations


class Grafo:
    def __init__(self, vertices: list[str]) -> None:
        self.vertices = vertices
        self._indice_por_rotulo = {rotulo: i for i, rotulo in enumerate(vertices)}
        if len(self._indice_por_rotulo) != len(vertices):
            raise ValueError("Rótulos de vértices repetidos.")

        self.arestas: list[tuple[int, int]] = []

    def adicionar_aresta(self, u_rotulo: str, v_rotulo: str) -> None:
        try:
            u = self._indice_por_rotulo[u_rotulo]
            v = self._indice_por_rotulo[v_rotulo]
        except KeyError as e:
            raise ValueError(f"Vértice inexistente na aresta: {e.args[0]!r}") from None

        if u == v:
            raise ValueError("Laços não são permitidos.")

        if u <= v:
            self.arestas.append((u, v))
        else:
            self.arestas.append((v, u))

    def remover_arestas_duplicadas(self) -> None:
        self.arestas = sorted(set(self.arestas))


def cobertura_de_vertices_aprox2(grafo: Grafo) -> set[int]:
    arestas_incidentes: list[set[int]] = [set() for _ in grafo.vertices]
    for indice_aresta, (u, v) in enumerate(grafo.arestas):
        arestas_incidentes[u].add(indice_aresta)
        arestas_incidentes[v].add(indice_aresta)

    arestas_nao_cobertas = set(range(len(grafo.arestas)))
    cobertura: set[int] = set()

    while arestas_nao_cobertas:
        indice_aresta = next(iter(arestas_nao_cobertas))
        u, v = grafo.arestas[indice_aresta]
        cobertura.add(u)
        cobertura.add(v)
        arestas_nao_cobertas -= arestas_incidentes[u]
        arestas_nao_cobertas -= arestas_incidentes[v]

    return cobertura


def cobertura_de_vertices_exata_branch_and_bound(grafo: Grafo) -> set[int]:
    n = len(grafo.vertices)
    m = len(grafo.arestas)

    if m == 0:
        return set()

    if n > 30 or m > 200:
        return cobertura_de_vertices_aprox2(grafo)

    mascara_incidente: list[int] = [0] * n
    for indice_aresta, (u, v) in enumerate(grafo.arestas):
        bit = 1 << indice_aresta
        mascara_incidente[u] |= bit
        mascara_incidente[v] |= bit

    mascara_todas_arestas = (1 << m) - 1

    cobertura_aproximada = cobertura_de_vertices_aprox2(grafo)
    melhor_mascara_cobertura = 0
    melhor_tamanho = len(cobertura_aproximada)
    for vertice in cobertura_aproximada:
        melhor_mascara_cobertura |= 1 << vertice

    def buscar(
        mascara_arestas_restantes: int,
        mascara_cobertura_escolhida: int,
        tamanho_escolhido: int,
    ) -> None:
        nonlocal melhor_mascara_cobertura, melhor_tamanho

        if mascara_arestas_restantes == 0:
            if tamanho_escolhido < melhor_tamanho:
                melhor_tamanho = tamanho_escolhido
                melhor_mascara_cobertura = mascara_cobertura_escolhida
            return

        if tamanho_escolhido >= melhor_tamanho:
            return

        indice_aresta = (mascara_arestas_restantes & -mascara_arestas_restantes).bit_length() - 1
        u, v = grafo.arestas[indice_aresta]

        if (mascara_cobertura_escolhida >> u) & 1 == 0:
            buscar(
                mascara_arestas_restantes & ~mascara_incidente[u],
                mascara_cobertura_escolhida | (1 << u),
                tamanho_escolhido + 1,
            )
        else:
            buscar(
                mascara_arestas_restantes & ~mascara_incidente[u],
                mascara_cobertura_escolhida,
                tamanho_escolhido,
            )

        if (mascara_cobertura_escolhida >> v) & 1 == 0:
            buscar(
                mascara_arestas_restantes & ~mascara_incidente[v],
                mascara_cobertura_escolhida | (1 << v),
                tamanho_escolhido + 1,
            )
        else:
            buscar(
                mascara_arestas_restantes & ~mascara_incidente[v],
                mascara_cobertura_escolhida,
                tamanho_escolhido,
            )

    buscar(mascara_todas_arestas, 0, 0)

    resultado: set[int] = set()
    for i in range(n):
        if (melhor_mascara_cobertura >> i) & 1:
            resultado.add(i)
    return resultado


def ler_grafo_da_entrada() -> Grafo:
    print("Entrada do grafo (não direcionado).")
    print("Informe a quantidade de vértices e depois os rótulos (um por linha).")

    n = int(input("Quantidade de vértices: ").strip())
    vertices: list[str] = []
    for i in range(n):
        rotulo = input(f"Vértice {i + 1}/{n}: ").strip()
        if not rotulo:
            raise ValueError("Rótulo de vértice vazio.")
        vertices.append(rotulo)

    grafo = Grafo(vertices)

    print("Agora informe as arestas como pares: u v (usando os rótulos acima).")
    m = int(input("Quantidade de arestas: ").strip())
    for i in range(m):
        raw = input(f"Aresta {i + 1}/{m}: ").strip().split()
        if len(raw) != 2:
            raise ValueError("Aresta inválida. Use o formato: u v")
        grafo.adicionar_aresta(raw[0], raw[1])

    grafo.remover_arestas_duplicadas()
    print()
    print("Arestas do grafo:")
    for u, v in grafo.arestas:
        print(f"{grafo.vertices[u]} -- {grafo.vertices[v]}")
    return grafo


def principal() -> None:
    grafo = ler_grafo_da_entrada()

    n = len(grafo.vertices)
    m = len(grafo.arestas)

    usar_exato = n <= 30 and m <= 200
    if not usar_exato:
        print()
        print("Grafo grande detectado. Utilizando aproximação.")
    cobertura = (
        cobertura_de_vertices_exata_branch_and_bound(grafo)
        if usar_exato
        else cobertura_de_vertices_aprox2(grafo)
    )
    rotulos_cobertura = [grafo.vertices[i] for i in sorted(cobertura)]

    print()
    print("Resultado — Cobertura de Vértices (Vertex Cover)")
    print(f"Método: {'exato (ramificação e poda)' if usar_exato else 'aproximação (2-aproximado)'}")
    print(
        f"Vértices escolhidos: {', '.join(rotulos_cobertura) if rotulos_cobertura else '(nenhum)'}"
    )
    print(f"Tamanho da cobertura: {len(cobertura)}")
    print(f"Quantidade de vértices (|V|): {n}")
    print(f"Quantidade de arestas (|E|): {m}")
    print()
    print("Análise de complexidade (resumo):")
    if usar_exato:
        print("- Problema é NP-Completo: não se espera algoritmo polinomial para o caso geral.")
        print("- Implementação exata usa busca com ramificação e poda (branch and bound); pior caso é exponencial.")
        print("- Tempo: O(2^|V|) no pior caso (dependendo do grafo e das podas).")
        print("- Memória: O(|V| + |E|) para armazenar o grafo + O(|V|) de profundidade de recursão.")
    else:
        print("- Problema é NP-Completo: por isso, aqui foi usada uma aproximação.")
        print("- Algoritmo 2-aproximado: escolhe uma aresta qualquer, adiciona os dois extremos e remove arestas incidentes.")
        print("- Garantia: solução com tamanho <= 2 * ótimo.")
        print("- Tempo: O(|V| + |E|) com estruturas de incidência.")
        print("- Memória: O(|V| + |E|).")


if __name__ == "__main__":
    principal()
