# 1. Base de dados da lanchonete
comidas = ['pizza', 'bolo', 'salgado', 'hamburguer']
bebidas = ['suco', 'refrigerante', 'água', 'café']

# 2. Adicionando novos itens (comidas)
novas_comidas = ['pastel', 'coxinha']
comidas.extend(novas_comidas)

# Unificando o cardápio e definindo o ponto de corte para o fatiamento
cardapio_completo = comidas + bebidas
qtd_comidas = len(comidas)

# 3. Exibição das três categorias
print("==========================================")
print("       SISTEMA DE LANCHONETE - MENU       ")
print("==========================================")

# Categoria 1: Todos em uma única linha (fatiamento total)
print("\n[CATEGORIA 1 - CARDÁPIO COMPLETO]")
print("Todos os itens:", ", ".join(cardapio_completo[:]))

# Categoria 2: Apenas Comidas (fatiamento do início até qtd_comidas)
print("\n[CATEGORIA 2 - APENAS COMIDAS]")
print("Opções de comida:", ", ".join(cardapio_completo[:qtd_comidas]))

# Categoria 3: Apenas Bebidas (fatiamento a partir de qtd_comidas)
print("\n[CATEGORIA 3 - APENAS BEBIDAS]")
print("Opções de bebida:", ", ".join(cardapio_completo[qtd_comidas:]))

print("\n==========================================")

# 4. Pergunta ao usuário
item_desejado = input("\nO que você quer comer hoje? ").strip().lower()

# Lista convertida para minúsculas para garantir a busca sem erros
cardapio_minusculo = [item.lower() for item in cardapio_completo]

# 5. Validação do pedido
if item_desejado in cardapio_minusculo:
    print(f"\nPerfeito! Saindo um(a) {item_desejado} caprichado(a)!")
else:
    # Fatiamento correto usando dois pontos normais :
    sugestoes = ", ".join(cardapio_completo[4:qtd_comidas])
    print(f"\n'{item_desejado}' não está no cardápio. Que tal você pedir: {sugestoes}?")