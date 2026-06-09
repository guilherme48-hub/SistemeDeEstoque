# Sistema de Estoque e Vendas

Projeto em Python para controlar produtos, vendas e relatorios pelo terminal.

## Como executar

1. Tenha o Python instalado.
2. Abra o terminal na pasta do projeto.
3. Execute:

```bash
python main.py
```

## Funcionalidades

- Cadastrar produto com codigo unico.
- Editar produto.
- Remover produto pelo codigo.
- Buscar produto por codigo usando busca binaria.
- Buscar produtos por nome usando busca linear.
- Registrar venda com validacao de estoque.
- Listar produtos ordenados por codigo.
- Filtrar produtos por categoria.
- Relatorio de estoque baixo.
- Salvar e carregar dados em arquivo JSON.
- Gerar log simples das operacoes.

## Arquivos do projeto

- `main.py`: menu e fluxo principal.
- `produto.py`: classe Produto e validacoes.
- `estoque.py`: operacoes de estoque, buscas e relatorios.
- `arquivos.py`: salvar e carregar dados em JSON.
- `dados_produtos.json`: dados de exemplo.
- `relatorio.md`: explicacao das escolhas de busca e ordenacao.

## Exemplos de uso

Ao abrir o sistema, escolha uma opcao do menu:

```text
1 - Cadastrar produto
4 - Buscar produto por codigo
6 - Registrar venda
7 - Listar produtos ordenados por codigo
0 - Sair
```

Exemplo de produto:

```text
Codigo: 101
Nome: Mouse Gamer
Categoria: Informatica
Preco: 89.90
Quantidade: 15
```
