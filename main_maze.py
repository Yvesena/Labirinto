# -*- coding: utf-8 -*-

import time
from maze import Maze
from collections import deque


def backtracking_com_pilha(maze: Maze) -> bool:
    """
    Executa o algoritmo de busca usando backtracking com pilha.
    """
    inicio = maze.get_init_pos_player()
    pilha = deque([inicio])
    visitados = set()

    while pilha:
        atual = pilha.pop()

        if atual in visitados:
            continue

        visitados.add(atual)

        # Verifica se é o prêmio
        if maze.find_prize(atual):
            print(f"🎯 Prêmio encontrado em {atual}")
            return True

        # Move o jogador para essa posição
        maze.mov_player(atual)
        time.sleep(0.02)  # Animação

        linha, coluna = atual
        vizinhos = [
            (linha - 1, coluna),  # cima
            (linha + 1, coluna),  # baixo
            (linha, coluna - 1),  # esquerda
            (linha, coluna + 1)   # direita
        ]

        for vizinho in vizinhos:
            if maze.is_free(vizinho) and vizinho not in visitados:
                pilha.append(vizinho)

    print("❌ Prêmio não foi encontrado.")
    return False


def configurar_labirinto(caminho_arquivo: str) -> Maze:
    """
    Cria o labirinto, carrega o mapa e posiciona jogador e prêmio.
    """
    maze = Maze()
    maze.load_from_csv(caminho_arquivo)
    maze.init_player()
    maze.run()
    maze.mov_player(maze.get_init_pos_player())
    return maze


def main():
    caminho_arquivo = "labirinto1.txt"
    maze = configurar_labirinto(caminho_arquivo)
    sucesso = backtracking_com_pilha(maze)
    if sucesso:
        print("✅ Caminho até o prêmio foi encontrado!")
    else:
        print("⚠️ Nenhum caminho possível.")


if __name__ == "__main__":
    main()
