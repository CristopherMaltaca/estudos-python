import csv
import os
from database.conexao import conectar
import platform
taxa_comissao = 0.15
def menu_relatorios():
    while True:
        print("\n" + "=" * 10, "MODULO DE RELATORIOS", "=" * 10)
        print("1 - Exibir funcionário que mais vendeu")
        print("2 - Calcular comissão dos funcionários")
        print("3 - Mostrar total geral de vendas")
        print("4 - Exportar dados para o Excel")
        print("5 - Voltar")
        escolha = int(input("Digite: "))
        if escolha == 1:
          melhor_vendedor()
        elif escolha == 2:
            calcular_comissao()
        elif escolha == 3:
            total_geral_vendas()
        elif escolha == 4:
            exportar_para_excel()
        elif escolha == 5:
            break

def melhor_vendedor():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT nome,cargo,vendas
    FROM funcionarios
    WHERE vendas > 0
    ORDER BY vendas DESC
    LIMIT 1
    """)
    resultado = cursor.fetchone()
    conn.close()
    print("\n" + "-" * 15, "DESTAQUE DE VENDAS", "-" * 15)
    if resultado:
        print(f"Funcionário do topo: {resultado[0]}")
        print(f"Cargo: {resultado[1]}")
        print(f"Total de peças vendidas: {resultado[2]} unidades.")
    else:
        print("Nenhuma venda registrada por funcionários até o momento.")
    print("-" * 50)

def calcular_comissao():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT f.nome, f.cargo, SUM(v.valor_total)
    FROM vendas v
    INNER JOIN funcionarios f ON v.funcionario_id = f.id
    GROUP BY f.id
    """)
    comissoes = cursor.fetchall()
    conn.close()
    print("\n" + "-" * 12, "RELATORIO DE COMISSOES", "-" * 12)
    if not comissoes:
        print("Nenhum valor acumulado para cálculo de comissão.")
        return
    for c in comissoes:
        total_faturado = c[2]
        comissao = total_faturado*taxa_comissao
        print(f"Funcionário: {c[0]} ({c[1]})")
        print(f"Comissão (15%): R$ {comissao:.2f}")
        print("." * 48)

def total_geral_vendas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT SUM(quantidade), SUM(valor_total)
    FROM vendas
    """)
    res_vendas = cursor.fetchone()
    cursor.execute("""
    SELECT SUM(estoque)
    FROM produtos
    """)
    res_estoque = cursor.fetchone()
    conn.close()
    qtd_vendida = res_vendas[0] if res_vendas[0] else 0
    faturamento = res_vendas[1] if res_vendas[1] else 0.0
    estoque_loja = res_estoque[0] if res_estoque[0] else 0
    print("\n" + "-" * 14, "TOTAL GERAL DE VENDAS", "-" * 14)
    print(f"Faturamento Bruto da Loja: R$ {faturamento:.2f}")
    print(f"Total de Peças Vendidas: {qtd_vendida} itens.")
    print(f"Estoque Atual Restante: {estoque_loja} itens.")
    print("-" * 51)


def exportar_para_excel():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT f.nome, f.cargo, f.vendas, COALESCE(SUM(v.valor_total), 0)
        FROM funcionarios f
        LEFT JOIN vendas v ON f.id = v.funcionario_id
        GROUP BY f.id
    """)
    dados_funcionarios = cursor.fetchall()
    conn.close()
    nome_arquivo = "relatorio_desempenho.csv"
    SALARIO_BASE = 1500
    with open(nome_arquivo, mode="w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(["Vendedor", "Cargo", "Pecas Vendidas", "Salario Base (R$)", "Comissao (R$)", "Total a Receber (R$)"])
        for linha in dados_funcionarios:
            nome, cargo, pecas, total_faturado_pelo_cara = linha
            comissao = round(total_faturado_pelo_cara * 0.15, 2)
            salario_total = round(SALARIO_BASE + comissao, 2)
            escritor.writerow([nome, cargo, pecas, SALARIO_BASE, comissao, salario_total])
    print(f"Relatório gerado com números nativos!")
    print("Abrindo o Painel Gerencial")
    caminho_painel = "Painel_Gerencial.xlsx"
    if os.path.exists(caminho_painel):
        sistema = platform.system()
    if sistema == "Windows":
        os.startfile(caminho_painel)
    elif sistema == "Darwin":
        os.system(f'open "{caminho_painel}"')