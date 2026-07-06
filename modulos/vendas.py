from database.conexao import conectar
from datetime import datetime

def salvar_log(mensagem):
    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    with open("historico.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"[{agora}] {mensagem}\n")

def menu_vendas():
    while True:
        print("\n" + "=" * 10, "Menu de Vendas", "=" * 10)
        print("1 - Registrar Venda\n2 - Ver Vendas Realizadas\n3 - Voltar")
        escolha = int(input("digite: "))
        if escolha == 1:
            registrar_venda()
        elif escolha == 2:
            ver_vendas()
        elif escolha == 3:
            break

def registrar_venda():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, tamanho, preco, estoque FROM produtos")
    lista_produtos = cursor.fetchall()
    print("\n" + "=" * 10, "PRODUTOS DISPONÍVEIS", "=" * 10)
    if not lista_produtos:
        print("Nenhum produto cadastrado no sistema! Cadastre um produto primeiro.")
        conn.close()
        return
    for p in lista_produtos:
        print(f"ID: {p[0]} | {p[1]} | Tam: {p[2]} | Preço: R$ {p[3]:.2f} | Estoque: {p[4]}")
    print("=" * 42)
    id_produto = int(input("Digite o ID do produto vendido: "))

    cursor.execute("SELECT nome, estoque, preco, tamanho FROM produtos WHERE id = ?", (id_produto,))
    produto = cursor.fetchone()
    if not produto:
        print("Produto não encontrado!")
        conn.close()
        return
    nome_produto, estoque_atual, preco_unitario, tamanho = produto
    qtd_venda = int(input(f"Quantidade de '{nome_produto}' Tam: ({tamanho}) a vender (Estoque atual: {estoque_atual}): "))
    if qtd_venda > estoque_atual:
        print("Venda cancelada: Estoque insuficiente!")
        conn.close()
        return
    cursor.execute("SELECT id, nome, cargo FROM funcionarios")
    lista_funcionarios = cursor.fetchall()
    print("\n--- VENDEDORES DISPONÍVEIS ---")
    if not lista_funcionarios:
        print("Nenhum funcionário cadastrado! Cadastre um funcionário primeiro.")
        conn.close()
        return
    for f in lista_funcionarios:
        print(f"ID: {f[0]} | Nome: {f[1]} | Cargo: {f[2]}")
    print("-" * 30)
    id_func = int(input("Digite o ID do funcionario que realizou a venda: "))
    cursor.execute("SELECT nome FROM funcionarios WHERE id = ?", (id_func,))
    funcionario = cursor.fetchone()
    if not funcionario:
        print("Funcionário não encontrado!")
        conn.close()
        return
    nome_func = funcionario[0]
    valor_total = qtd_venda * preco_unitario
    cursor.execute("UPDATE produtos SET estoque = estoque - ? WHERE id = ?", (qtd_venda, id_produto))
    cursor.execute("UPDATE funcionarios SET vendas = vendas + ? WHERE id = ?", (qtd_venda, id_func))
    cursor.execute("""
        INSERT INTO vendas (produto_id, funcionario_id, quantidade, valor_total)
        VALUES (?, ?, ?, ?)
    """, (id_produto, id_func, qtd_venda, valor_total))
    conn.commit()
    conn.close()
    salvar_log(f"Venda realizada: Vendedor '{nome_func}' vendeu {qtd_venda}x '{nome_produto}' (Tam: {tamanho}) - Total: R${valor_total}")
    print(f"\nVenda realizada com sucesso!")
    print(f"Produto: {nome_produto} x {qtd_venda} | Total: R$ {valor_total:.2f} | Vendedor: {nome_func}")

def ver_vendas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT v.id, p.nome, f.nome, v.quantidade, v.valor_total 
        FROM vendas v
        INNER JOIN produtos p ON v.produto_id = p.id
        INNER JOIN funcionarios f ON v.funcionario_id = f.id
    """)
    vendas = cursor.fetchall()
    conn.close()
    salvar_log("O usuário consultou o histórico de vendas no terminal.")
    print("\n" + "-" * 15, "HISTÓRICO DE VENDAS", "-" * 15)
    if not vendas:
        print("Nenhuma venda registrada até o momento.")
        return
    for v in vendas:
        print(f"Venda ID: {v[0]} | Produto: {v[1]} | Vendedor: {v[2]} | Qtd: {v[3]} | Total: R$ {v[4]:.2f}")




