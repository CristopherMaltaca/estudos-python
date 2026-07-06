from database.conexao import criar_tabelas
from modulos.produtos import menu_produtos
from modulos.funcionarios import menu_funcionarios
from modulos.vendas import menu_vendas
from modulos.relatorios import menu_relatorios
from datetime import datetime
criar_tabelas()



def salvar_log(mensagem):
    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    with open("historico.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"[{agora}] {mensagem}\n")

def limpar_historico():
    with open("historico.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("")
    print("Histórico de logs limpo com sucesso!")

def cadastro_menu():
    salvar_log("Sistema iniciado - Usuário entrou no menu principal.")
    while True:
        print("=" * 10, "Menu", "=" * 10 )
        print("1 - Produtos\n2 - Funcionarios\n3 - Vendas\n4 - Relatorios\n5 - Resetar todo o sistema\n6 - Resetar LOGS\n7 - Sair")
        menu = int(input("digite: "))
        if menu == 1:
            menu_produtos()
        elif menu == 2:
            menu_funcionarios()
        elif menu == 3:
            menu_vendas()
        elif menu == 4:
            menu_relatorios()
        elif menu == 5:
            escolha = input("Tem certeza que deseja apagar TUDO? (S/N): ").upper()
            if escolha == "S":
                from database.conexao import conectar
                conn = conectar()
                cursor = conn.cursor()
                try:
                    cursor.execute("DELETE FROM vendas")
                    cursor.execute("DELETE FROM funcionarios")
                    cursor.execute("DELETE FROM produtos")
                    cursor.execute("UPDATE sqlite_sequence SET seq = 0 WHERE name IN ('vendas', 'funcionarios', 'produtos')")
                    conn.commit()
                    salvar_log("O sistema foi totalmente resetado e o banco de dados foi zerado.")
                    print("Tudo zerado!")
                except Exception as e:
                    print(f"Erro: {e}")
                finally:
                    conn.close()
        elif menu == 6:
             limpar_historico()
        elif menu == 7:
            salvar_log("Sistema encerrado pelo usuário.")
            break

cadastro_menu()
