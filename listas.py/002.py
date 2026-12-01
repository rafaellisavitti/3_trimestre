# 1. Criando a lista do cardápio inicial
cardapio = ['pizza', 'bolo', 'salgado', 'hamburguer', 'suco', 'refrigerante', 'água', 'café']

# 2. Usando o .remove() para retirar um item pelo nome
cardapio.remove('bolo')

# 3. Usando o .insert() para adicionar um item numa posição específica
cardapio.insert(1, 'pastel')

# 4. Usando o .pop() para remover e retornar um item pelo índice (ex: remove o último item 'café')
item_removido = cardapio.pop()
print(f"Item removido com .pop(): {item_removido}\n")

# 5. Fatiamento para separar comidas e bebidas
# Temos 4 comidas ('pizza', 'pastel', 'salgado', 'hamburguer') e 3 bebidas ('suco', 'refrigerante', 'água')
comidas = cardapio[:4]
bebidas = cardapio[4:]

# 6. Exibição das três categorias
print("--- CARDÁPIO COMPLETO ---")
print("1. Todos os itens:", cardapio[:])

print("\n--- COMIDAS ---")
print("2. Apenas comidas:", comidas)

print("\n--- BEBIDAS ---")
print("3. Apenas bebidas:", bebidas)