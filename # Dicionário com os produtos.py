# Dicionário com os produtos
estoque = {
    "tomate": [1000, 2.30],
    "alface": [500, 0.45],
    "batata": [2000, 1.20],
    "feijão": [100, 1.50]
}

# Exibindo os produtos disponíveis
print("Produtos disponíveis:")
for produto, dados in estoque.items():
    print(f"{produto} - Quantidade: {dados[0]} - Preço: R$ {dados[1]:.2f}")

# Escolha do produto
produto = input("\nDigite o nome do produto que deseja comprar: ").lower()

# Verifica se o produto existe
if produto in estoque:

    quantidade = int(input("Digite a quantidade desejada: "))

    quantidade_estoque = estoque[produto][0]
    preco = estoque[produto][1]

    # Verifica se há estoque suficiente
    if quantidade <= quantidade_estoque:

        valor_total = quantidade * preco

        # Atualiza o estoque
        estoque[produto][0] -= quantidade

        print(f"\nValor total da compra: R$ {valor_total:.2f}")

    else:
        print("\nQuantidade indisponível em estoque.")

else:
    print("\nProduto não encontrado.")

# Exibindo o estoque atualizado
print("\nEstoque atualizado:")
for produto, dados in estoque.items():
    print(f"{produto} - Quantidade: {dados[0]}")