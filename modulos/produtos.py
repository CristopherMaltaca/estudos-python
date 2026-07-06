from database import conexao
from database.conexao import conectar
from datetime import datetime

def salvar_log(mensagem):
    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    with open("historico.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"[{agora}] {mensagem}\n")

def menu_produtos():
    while True:
        print("=" * 10, "Menu dos Produtos", "=" * 10 )
        print("1 - Cadastrar produto\n2 - Ver produtos\n3 - Adicionar estoque\n4 - Remover produto\n5 - Voltar")
        menu_produto = int(input("Digite: "))
        if menu_produto == 1:
            cadastrar_produto()
        elif menu_produto == 2:
            listar_produtos()
        elif menu_produto == 3:
            entrada_estoques()
        elif menu_produto == 4:
            remover_produto()
        elif menu_produto == 5:
            break
def cadastrar_produto():
    conn = conectar()
    cursor = conn.cursor()

    nome = input("Digite o nome do produto: ")
    estoque = int(input("Quantas pecas veio desse modelo: "))
    lista = [nome] * estoque
    catalago = {}

    for i in range(1, estoque + 1):
        print(f"\n--- Cadastro do {i}º item ---")
        tamanho = input("Digite o tamanho da roupa (P,M,G,GG): ").upper()
        preco = float(input("Preço: "))
        if preco < 0:
            print("Valor invalido!")
            return
        chave_item = f"{nome} - Item {i}"
        catalago[chave_item] = {
            "tamanho": tamanho,
            "preco": preco
        }
        print("\n====== Catalogo ======")
        print(catalago)
        cursor.execute("""
                       INSERT INTO produtos (nome, estoque, tamanho, preco)
                       VALUES (?, ?, ?, ?)
        """, (nome, 1, tamanho, preco))
        salvar_log(f"Novo produto cadastrado: '{nome}':R${preco}")
    conn.commit()
    conn.close()
    print("\nProdutos cadastrados com sucesso!")
def listar_produtos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()
    conn.close()
    salvar_log("O usuário consultou a lista de produtos/estoque no terminal.")
    print("\n--- PRODUTOS ---")
    for p in produtos:
        print(f"ID: {p[0]} | Nome: {p[1]} | Qnd no Estoque: {p[2]} | Tamanho: {p[3]} | Preço: {p[4]}")
def entrada_estoques():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, estoque, tamanho, preco FROM produtos")
    produtos = cursor.fetchall()
    print("\n" + "=" * 10, "ENTRADA DE ESTOQUE", "=" * 10)
    if not produtos:
        print("Nenhum produto cadastrado no sistema!")
        conn.close()
        return
    for p in produtos:
        print(f"ID: {p[0]} | Nome: {p[1]} | Tam: {p[3]} | Estoque Atual: {p[2]} | Preço: R$ {p[4]:.2f}")
    print("-" * 40)
    id_produto = int(input("Digite o ID da roupa que está chegando: "))
    quantidade = int(input("Digite a quantidade que vai entrar no estoque: "))
    cursor.execute("SELECT nome, tamanho, estoque FROM produtos WHERE id = ?", (id_produto,))
    produto = cursor.fetchone()
    if not produto:
        print("Produto não encontrado!")
        conn.close()
        return
    nome_produto, tamanho_produto, estoque_atual = produto
    cursor.execute("""
        UPDATE produtos
        SET estoque = estoque + ?
        WHERE id = ?
    """, (quantidade, id_produto))
    conn.commit()
    conn.close()
    novo_estoque = estoque_atual + quantidade
    salvar_log(f"Entrada de estoque: Adicionadas {quantidade} unidades de '{nome_produto}' (Tam: {tamanho_produto}). Novo estoque total: {novo_estoque}")
    print(f"Estoque atualizado! '{nome_produto}' Tam: ({tamanho_produto}) agora tem {estoque_atual + quantidade} unidades.")

def remover_produto():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, tamanho, estoque FROM produtos")
    produtos = cursor.fetchall()
    print("\n" + "=" * 10, "REMOVER PRODUTO", "=" * 10)
    if not produtos:
        print("Nenhum produto cadastrado para remover.")
        conn.close()
        return
    for p in produtos:
        print(f"ID: {p[0]} | Nome: {p[1]} | Tam: {p[2]} | Estoque: {p[3]}")
    print("-" * 35)
    id_produto = int(input("Digite o ID do produto que deseja excluir permanentemente: "))
    cursor.execute("SELECT nome FROM produtos WHERE id = ?", (id_produto,))
    produto = cursor.fetchone()
    if not produto:
        print("Produto não encontrado!")
        conn.close()
        return
    try:
        cursor.execute("DELETE FROM vendas WHERE produto_id = ?", (id_produto,))
        cursor.execute("DELETE FROM produtos WHERE id = ?", (id_produto,))
        conn.commit()
        salvar_log(f"Produto '{produto[0]}' (ID {id_produto}) foi removido permanentemente.")
        print(f"Produto '{produto[0]}' (ID {id_produto}) e suas vendas foram removidos!")
    except Exception as e:
        print(f"Erro ao deletar produto: {e}")
    conn.close()
