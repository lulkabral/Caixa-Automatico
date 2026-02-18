class Produto:
    def __init__(self, nome, preco, codigo):
        self.nome = nome
        self.preco = preco
        self.codigo = codigo
         
class Venda:
    def __init__(self):
        self.total = 0
        self.itens = []
        self.quantidade = 0
    def adicionar_produto(self,produto):
        self.itens.append(produto)
        self.total += produto.preco
        self.quantidade += 1
    def finalizar_venda(self):
        print("Venda finalizada!")
        print("Itens:", self.quantidade)
        print("Total: R$", self.total)

class Estoque:
    def __init__(self):
        self.produtos = {}
    def adicionar_produto(self, produto):
        self.produtos[produto.codigo] = produto
    def buscar_produto(self,codigo):
        return self.produtos [codigo]

class Caixa:
    def __init__(self):
        self.estoque = Estoque()
        self.venda_atual = Venda()
    def passar_produtos(self, codigo):
            produto = self.estoque.buscar_produto(codigo)
            self.venda_atual.adicionar_produto(produto)
            


# estoque = Estoque()

# banana = Produto("Banana", 2.50, "001")
# leite = Produto("Leite", 4.99, "002")

# estoque.adicionar_produto(banana)
# estoque.adicionar_produto(leite)

# produto = estoque.buscar_produto("001")
# print(produto.nome)
# print(produto.preco)


# banana = Produto("Banana", 2.50, "001")
# leite = Produto("Leite", 4.99, "002")

# venda = Venda()
# venda.adicionar_produto(banana)
# venda.adicionar_produto(leite)

# print(venda.quantidade)
# print(venda.total)

# venda.finalizar_venda()