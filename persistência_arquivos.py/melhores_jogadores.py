# 1. Abre o arquivo jogadores.txt para leitura e lê todas as linhas
with open("jogadores.txt", "r", encoding="utf-8") as arquivo:
    linhas = [linha.strip() for linha in arquivo.readlines() if linha.strip()]

# 2. Inicializa as variáveis para a busca
maior_pontuacao = None
melhor_jogador = ""

# 3. Avança de 2 em 2 linhas (linha i: nome, linha i+1: pontuação)
for i in range(0, len(linhas) - 1, 2):
    nome = linhas[i]
    pontuacao_atual = int(linhas[i+1])

    # Compara a pontuação atual com a maior registrada
    if maior_pontuacao is None or pontuacao_atual > maior_pontuacao:
        maior_pontuacao = pontuacao_atual
        melhor_jogador = nome

# 4. Exibe o resultado final no terminal
if melhor_jogador:
    print(f'Melhor jogador: {melhor_jogador} com {maior_pontuacao} pontos')
else:
    print('Nenhum jogador encontrado no arquivo.')