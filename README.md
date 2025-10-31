## Loan Approval Analysis

Resumo
- Pipeline enxuto de ETL que demonstra leitura e padronização de um CSV de empréstimos e carga em PostgreSQL.
- Objetivo do repositório: mostrar manipulação de dados com pandas e integração com banco via SQLAlchemy/psycopg2.

O que há no projeto (fatos observáveis)
- data/raw/emprestimos_exemplo.csv  
  - CSV de exemplo com colunas: name, city, income, credit_score, loan_amount, years_employed, points, loan_approved
- scripts/load_to_postgres.py  
  - Lê CSV em data/processed/emprestimos_formatado_metabase.csv
  - Padroniza cabeçalhos para: nome, cidade, renda, pontuacao_credito, valor_emprestimo, anos_empregado, pontos, emprestimo_aprovado
  - Converte colunas numéricas (renda, valor_emprestimo, pontos) para float (substitui vírgula por ponto)
  - Aplica regra de negócio: emprestimo_aprovado = True se pontuacao_credito > 650 e renda > 50000
  - Cria a tabela `aprovacoes_emprestimos` se não existir e faz TRUNCATE antes de inserir
  - Insere dados usando df.to_sql(...) via SQLAlchemy
- database/db_config.env  
  - Arquivo .env esperado com variáveis: DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT

Instalação e execução (Linux)
1. (Opcional) criar ambiente virtual:
   python3 -m venv .venv && source .venv/bin/activate
2. Instalar dependências:
   pip install pandas sqlalchemy psycopg2-binary python-dotenv
3. Criar arquivo de configuração:
   database/db_config.env
   Exemplo:
   ```
   DB_NAME=emprestimo
   DB_USER=postgres
   DB_PASSWORD=sua_senha
   DB_HOST=localhost
   DB_PORT=5432
   ```
4. Garantir que o CSV processado exista em:
   data/processed/emprestimos_formatado_metabase.csv
5. Executar:
   python3 scripts/load_to_postgres.py

Comportamentos importantes (visíveis no código)
- O script espera um CSV já formatado/renomeado; ele sobrescreve a tabela alvo (TRUNCATE) antes da carga — cuidado em ambientes com dados de produção.
- A regra de aprovação é aplicada explicitamente no script: pontuacao_credito > 650 e renda > 50000.
- Tipos numéricos são padronizados substituindo vírgulas por pontos e convertendo para float.

Para recrutadores
- Repositório direto ao ponto para avaliação técnica: mostra habilidade em ETL com pandas, criação de esquema via SQL no script e integração com PostgreSQL usando SQLAlchemy/psycopg2.
- Código fácil de executar e revisar; ideal para demonstração prática de pipeline simples.

Sugestões de melhoria (opcionais)
- adicionar database/db_config.env.template
- adicionar requirements.txt
- adicionar script que converta automaticamente data/raw/... → data/processed/...

```// filepath: /home/caldeirao/projetos/loan_approval_analysis/loan_approval_analysis/README.md
# Loan Approval Analysis

Resumo
- Pipeline enxuto de ETL que demonstra leitura e padronização de um CSV de empréstimos e carga em PostgreSQL.
- Objetivo do repositório: mostrar manipulação de dados com pandas e integração com banco via SQLAlchemy/psycopg2.

O que há no projeto (fatos observáveis)
- data/raw/emprestimos_exemplo.csv  
  - CSV de exemplo com colunas: name, city, income, credit_score, loan_amount, years_employed, points, loan_approved
- scripts/load_to_postgres.py  
  - Lê CSV em data/processed/emprestimos_formatado_metabase.csv
  - Padroniza cabeçalhos para: nome, cidade, renda, pontuacao_credito, valor_emprestimo, anos_empregado, pontos, emprestimo_aprovado
  - Converte colunas numéricas (renda, valor_emprestimo, pontos) para float (substitui vírgula por ponto)
  - Aplica regra de negócio: emprestimo_aprovado = True se pontuacao_credito > 650 e renda > 50000
  - Cria a tabela `aprovacoes_emprestimos` se não existir e faz TRUNCATE antes de inserir
  - Insere dados usando df.to_sql(...) via SQLAlchemy
- database/db_config.env  
  - Arquivo .env esperado com variáveis: DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT

Instalação e execução (Linux)
1. (Opcional) criar ambiente virtual:
   python3 -m venv .venv && source .venv/bin/activate
2. Instalar dependências:
   pip install pandas sqlalchemy psycopg2-binary python-dotenv
3. Criar arquivo de configuração:
   database/db_config.env
   Exemplo:
   ```
   DB_NAME=emprestimo
   DB_USER=postgres
   DB_PASSWORD=sua_senha
   DB_HOST=localhost
   DB_PORT=5432
   ```
4. Garantir que o CSV processado exista em:
   data/processed/emprestimos_formatado_metabase.csv
5. Executar:
   python3 scripts/load_to_postgres.py

Comportamentos importantes (visíveis no código)
- O script espera um CSV já formatado/renomeado; ele sobrescreve a tabela alvo (TRUNCATE) antes da carga — cuidado em ambientes com dados de produção.
- A regra de aprovação é aplicada explicitamente no script: pontuacao_credito > 650 e renda > 50000.
- Tipos numéricos são padronizados substituindo vírgulas por pontos e convertendo para float.

Para recrutadores
- Repositório direto ao ponto para avaliação técnica: mostra habilidade em ETL com pandas, criação de esquema via SQL no script e integração com PostgreSQL usando SQLAlchemy/psycopg2.
- Código fácil de executar e revisar; ideal para demonstração prática de pipeline simples.

Sugestões de melhoria (opcionais)
- adicionar database/db_config.env.template
- adicionar requirements.txt
- adicionar script que converta automaticamente data/raw/... → data/processed/...
