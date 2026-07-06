# Sistema de Loja de Roupas com Integração Excel e Banco de Dados 

Este projeto é um sistema completo para gerenciamento de uma loja de roupas, cobrindo o controle de vendas, estoque de produtos, relatórios e administração de funcionários. 

O software foi desenvolvido de forma modular em Python, utiliza um banco de dados SQLite (`loja.db`) para armazenamento seguro e possui uma forte integração com planilhas para análise de gestão.

---

## Como atualizar o Painel Gerencial do Excel

Para atualizar os dados no EXCEL, basta ir em DADOS, atualizar DADOS.
OBS: Toda vez que fizer uma alteracao no terminal com a planilha do EXCEL aberta e tentar atualizar dados, nao vai ocorrer. Deve-se fechar o excel, e pelo terminal abrir de volta (Relatorios => Exportar dados para o Excel)

---

## Tecnologias Utilizadas
- **Python 3** (Lógica geral do sistema e modularização)
- **SQLite** (Banco de dados relacional para persistência de dados)
- **Excel (.xlsx)** (Painel gerencial para relatórios avançados e dashboards)

## Estrutura do Projeto
- `main.py`: Ponto de entrada do sistema.
- `database/`: Conexão e scripts do banco de dados SQLite.
- `modulos/`: Separação das regras de negócio (produtos, vendas, funcionários e relatórios).

## Sistema de Auditoria e Logs (Bloco de Notas)
Para garantir a segurança e a rastreabilidade do sistema, o software conta com um mecanismo automático de **logging** gravado diretamente em arquivos de texto (`.txt`). 
- **O que é registrado:** Todas as operações críticas do sistema (como logins, movimentações de estoque, vendas e erros estruturais) são salvas com data e horário.
- **Objetivo:** Facilitar a manutenção do código e auditoria de ações dentro da loja de roupas.
