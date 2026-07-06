from database.conexao import conectar
from datetime import datetime

def salvar_log(mensagem):
    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    with open("historico.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"[{agora}] {mensagem}\n")

def menu_funcionarios():
    while True:
        print("=" * 10, "Menu dos Funcionarios", "=" * 10)
        print("1 - Cadastrar Funcionario\n2 - Ver funcionarios\n3 - Remover funcionario\n4 - Voltar ")
        escolha = int(input("digite o numero: "))
        if escolha == 1:
            cadastrar_funcionario()
        elif escolha == 2:
            ver_funcionairos()
        elif escolha == 3:
            remover_funcinario()
        elif escolha == 4:
            break

def cadastrar_funcionario():
    conn = conectar()
    cursor = conn.cursor()
    nome = input("Nome do funcionário: ")
    cargo = input("Cargo do funcionario: ")
    cursor.execute("""
        INSERT INTO funcionarios(nome,cargo,vendas)
        VALUES(?,?,?)
    """, (nome,cargo,0))
    conn.commit()
    salvar_log(f"Novo funcionário cadastrado: '{nome},cargo: {cargo}'")
    conn.close()
    print("Funcionário cadastrado!")

def ver_funcionairos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM funcionarios")
    funcionarios = cursor.fetchall()
    conn.close()
    salvar_log("O usuário consultou a lista de funcionários cadastrados no terminal.")
    print("\n--- FUNCIONARIOS ---")
    if not funcionarios:
        print("Não existem funcionários cadastrados no sistema.")
        return
    for f in funcionarios:
        print(f"Cadastro do funcionario\nID: {f[0]}\nNome: {f[1]}\nCargo: {f[2]}\nVendas: {f[3]}")

def remover_funcinario():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, cargo, vendas FROM funcionarios")
    funcionarios = cursor.fetchall()
    print("\n" + "=" * 10, "REMOVER FUNCIONARIOS", "=" * 10)
    if not funcionarios:
        print("Nenhum funcionario cadastrado para remover.")
        conn.close()
        return
    for f in funcionarios:
         print(f"ID: {f[0]} | Nome: {f[1]} | Cargo: {f[2]} | Vendas: {f[3]}")
    print("-" * 35)
    id_funcionario = int(input("Digite o ID do funcionario que deseja excluir permanentemente: "))
    cursor.execute("SELECT nome FROM funcionarios WHERE id = ?", (id_funcionario,))
    funcionario = cursor.fetchone()
    if not funcionario:
        print("Funcionário não encontrado!")
        conn.close()
        return
    try:
        cursor.execute("DELETE FROM vendas WHERE funcionario_id = ?", (id_funcionario,))
        cursor.execute("DELETE FROM funcionarios WHERE id = ?", (id_funcionario,))
        conn.commit()
        salvar_log(f"Funcionário '{funcionario[0]}' (ID {id_funcionario}) foi removido permanentemente.")
        print(f"Funcionário '{funcionario[0]}' (ID {id_funcionario}) e seu histórico de vendas foram removidos")
    except Exception as e:
        print(f"Erro ao deletar funcionário: {e}")
    conn.close()