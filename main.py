

from arquivos import carregar_produtos, salvar_produtos
from estoque import Estoque


def ler_int(mensagem, minimo=None):
    while True:
        try:
            valor = int(input(mensagem))
            if minimo is not None and valor < minimo:
                print(f"Digite um valor maior ou igual a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Entrada invalida. Digite um numero inteiro.")


def ler_float(mensagem, minimo=None):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if minimo is not None and valor < minimo:
                print(f"Digite um valor maior ou igual a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Entrada invalida. Digite um numero.")


def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Esse campo nao pode ser vazio.")


def mostrar_produto(produto):
    print(
        f"Codigo: {produto.codigo} | Nome: {produto.nome} | "
        f"Categoria: {produto.categoria} | Preco: R$ {produto.preco:.2f} | "
        f"Qtd: {produto.quantidade}"
    )


def mostrar_lista(produtos):
    if not produtos:
        print("Nenhum produto encontrado.")
        return

    for produto in produtos:
        mostrar_produto(produto)


def menu():
    print("\n===== SISTEMA DE ESTOQUE E VENDAS =====")
    print("1 - Cadastrar produto")
    print("2 - Editar produto")
    print("3 - Remover produto")
    print("4 - Buscar produto por codigo")
    print("5 - Buscar produtos por nome")
    print("6 - Registrar venda")
    print("7 - Listar produtos ordenados por codigo")
    print("8 - Listar produtos por categoria")
    print("9 - Relatorio de estoque baixo")
    print("10 - Menor e maior preco")
    print("11 - Salvar dados")
    print("0 - Sair")


def cadastrar(estoque):
    codigo = ler_int("Codigo: ", minimo=1)
    nome = ler_texto("Nome: ")
    categoria = ler_texto("Categoria: ")
    preco = ler_float("Preco: ", minimo=0.01)
    quantidade = ler_int("Quantidade: ", minimo=0)
    estoque.cadastrar_produto(codigo, nome, categoria, preco, quantidade)
    print("Produto cadastrado com sucesso!")


def editar(estoque):
    codigo = ler_int("Codigo do produto: ", minimo=1)
    produto = estoque.buscar_por_codigo(codigo)
    if produto is None:
        print("Produto nao encontrado.")
        return

    print("Deixe vazio para manter o valor atual.")
    nome = input(f"Nome atual ({produto.nome}): ").strip() or None
    categoria = input(f"Categoria atual ({produto.categoria}): ").strip() or None

    preco_txt = input(f"Preco atual ({produto.preco}): ").strip()
    preco = float(preco_txt.replace(",", ".")) if preco_txt else None

    qtd_txt = input(f"Quantidade atual ({produto.quantidade}): ").strip()
    quantidade = int(qtd_txt) if qtd_txt else None

    estoque.editar_produto(codigo, nome, categoria, preco, quantidade)
    print("Produto editado com sucesso!")


def main():
    estoque = Estoque(carregar_produtos())
    print("Dados carregados com sucesso.")

    while True:
        menu()
        opcao = input("Escolha uma opcao: ").strip()

        try:
            if opcao == "1":
                cadastrar(estoque)
            elif opcao == "2":
                editar(estoque)
            elif opcao == "3":
                codigo = ler_int("Codigo: ", minimo=1)
                estoque.remover_produto(codigo)
                print("Produto removido com sucesso!")
            elif opcao == "4":
                codigo = ler_int("Codigo: ", minimo=1)
                produto = estoque.buscar_por_codigo(codigo)
                mostrar_produto(produto) if produto else print("Produto nao encontrado.")
            elif opcao == "5":
                nome = ler_texto("Nome ou parte do nome: ")
                mostrar_lista(estoque.buscar_por_nome(nome))
            elif opcao == "6":
                codigo = ler_int("Codigo: ", minimo=1)
                quantidade = ler_int("Quantidade vendida: ", minimo=1)
                estoque.registrar_venda(codigo, quantidade)
                print("Venda registrada com sucesso!")
            elif opcao == "7":
                mostrar_lista(estoque.listar_ordenado_por_codigo())
            elif opcao == "8":
                categoria = ler_texto("Categoria: ")
                mostrar_lista(estoque.listar_por_categoria(categoria))
            elif opcao == "9":
                limite = ler_int("Limite de estoque baixo: ", minimo=0)
                mostrar_lista(estoque.relatorio_estoque_baixo(limite))
            elif opcao == "10":
                menor = estoque.menor_preco()
                maior = estoque.maior_preco()
                print("Menor preco:")
                mostrar_produto(menor) if menor else print("Nenhum produto cadastrado.")
                print("Maior preco:")
                mostrar_produto(maior) if maior else print("Nenhum produto cadastrado.")
            elif opcao == "11":
                salvar_produtos(estoque.produtos)
                print("Dados salvos com sucesso!")
            elif opcao == "0":
                salvar_produtos(estoque.produtos)
                print("Dados salvos. Encerrando o sistema...")
                break
            else:
                print("Opcao invalida.")
        except ValueError as erro:
            print(f"Erro: {erro}")


if __name__ == "__main__":
    main()
