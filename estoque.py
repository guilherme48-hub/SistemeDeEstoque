

from datetime import datetime

from produto import Produto


class Estoque:
    

    def __init__(self, produtos=None):
        self.produtos = produtos or []  # vetor nao ordenado
        self.produtos_ordenados = sorted(self.produtos, key=lambda p: p.codigo)

    def _sincronizar_ordenado(self):
        self.produtos_ordenados = sorted(self.produtos, key=lambda p: p.codigo)

    def _registrar_log(self, mensagem):
        data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        with open("log_operacoes.txt", "a", encoding="utf-8") as arquivo:
            arquivo.write(f"[{data}] {mensagem}\n")

    def cadastrar_produto(self, codigo, nome, categoria, preco, quantidade):
        if self.buscar_por_codigo(codigo) is not None:
            raise ValueError("Ja existe um produto com esse codigo.")

        produto = Produto(codigo, nome, categoria, preco, quantidade)
        self.produtos.append(produto)
        self._sincronizar_ordenado()
        self._registrar_log(f"Produto cadastrado: {codigo} - {nome}")
        return produto

    def editar_produto(self, codigo, nome=None, categoria=None, preco=None, quantidade=None):
        produto = self.buscar_por_codigo(codigo)
        if produto is None:
            raise ValueError("Produto nao encontrado.")

        if nome is not None and nome.strip():
            produto.nome = nome
        if categoria is not None and categoria.strip():
            produto.categoria = categoria
        if preco is not None:
            if preco <= 0:
                raise ValueError("O preco deve ser positivo.")
            produto.preco = preco
        if quantidade is not None:
            if quantidade < 0:
                raise ValueError("A quantidade nao pode ser negativa.")
            produto.quantidade = quantidade

        produto.validar()
        self._sincronizar_ordenado()
        self._registrar_log(f"Produto editado: {codigo}")
        return produto

    def remover_produto(self, codigo):
        produto = self.buscar_por_codigo(codigo)
        if produto is None:
            raise ValueError("Produto nao encontrado.")

        self.produtos.remove(produto)
        self._sincronizar_ordenado()
        self._registrar_log(f"Produto removido: {codigo}")

    def buscar_por_codigo(self, codigo):
        
        inicio = 0
        fim = len(self.produtos_ordenados) - 1

        while inicio <= fim:
            meio = (inicio + fim) // 2
            produto = self.produtos_ordenados[meio]

            if produto.codigo == codigo:
                return produto
            if produto.codigo < codigo:
                inicio = meio + 1
            else:
                fim = meio - 1

        return None

    def buscar_por_nome(self, nome):
        
        termo = nome.lower().strip()
        return [produto for produto in self.produtos if termo in produto.nome.lower()]

    def registrar_venda(self, codigo, quantidade_vendida):
        produto = self.buscar_por_codigo(codigo)
        if produto is None:
            raise ValueError("Produto nao encontrado.")
        if quantidade_vendida <= 0:
            raise ValueError("A quantidade vendida deve ser positiva.")
        if quantidade_vendida > produto.quantidade:
            raise ValueError("Estoque insuficiente para essa venda.")

        produto.quantidade -= quantidade_vendida
        self._registrar_log(
            f"Venda registrada: {quantidade_vendida} unidade(s) do produto {codigo}"
        )
        return produto

    def listar_ordenado_por_codigo(self):
        return self.produtos_ordenados

    def listar_por_categoria(self, categoria):
        termo = categoria.lower().strip()
        return [produto for produto in self.produtos if produto.categoria.lower() == termo]

    def relatorio_estoque_baixo(self, limite):
        return [produto for produto in self.produtos if produto.quantidade < limite]

    def menor_preco(self):
        if not self.produtos:
            return None
        return min(self.produtos, key=lambda p: p.preco)

    def maior_preco(self):
        if not self.produtos:
            return None
        return max(self.produtos, key=lambda p: p.preco)
