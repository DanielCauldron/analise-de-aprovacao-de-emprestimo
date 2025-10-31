#!/usr/bin/env python3
"""
Carrega CSV para PostgreSQL usando SQLAlchemy e aplica regra automática de aprovação de empréstimo.

Banco: emprestimo
Tabela: aprovacoes_emprestimos
Regra: emprestimo_aprovado = True se pontuacao_credito > 650 e renda > 50000
"""

import os
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# --- 1️⃣ Carregar variáveis do .env ---
env_path = Path(__file__).resolve().parents[1] / "database" / "db_config.env"
load_dotenv(dotenv_path=env_path)

DB_NAME = os.getenv("DB_NAME", "emprestimo")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")

# --- 2️⃣ Criar engine ---
def get_engine():
    url = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    return create_engine(url)

engine = get_engine()

# --- 3️⃣ Caminho do CSV ---
csv_path = Path("/home/caldeirao/projetos/loan_approval_analysis/loan_approval_analysis/data/processed/emprestimos_formatado_metabase.csv")
if not csv_path.exists():
    raise FileNotFoundError(f"Arquivo CSV não encontrado: {csv_path}")

# --- 4️⃣ Ler CSV (separador correto) ---
df = pd.read_csv(csv_path, sep=",", encoding="utf-8")

# --- 5️⃣ Padronizar colunas ---
expected_columns = [
    "nome", "cidade", "renda", "pontuacao_credito",
    "valor_emprestimo", "anos_empregado", "pontos", "emprestimo_aprovado"
]
df = df.iloc[:, :8]
df.columns = expected_columns

# --- 6️⃣ Padronizar formatos numéricos ---
for col in ["renda", "valor_emprestimo", "pontos"]:
    df[col] = df[col].astype(str).str.replace(",", ".", regex=False).astype(float)

# --- 7️⃣ Aplicar regra de aprovação ---
df["emprestimo_aprovado"] = (
    (df["pontuacao_credito"] > 650) & (df["renda"] > 50000)
)

# --- 8️⃣ Criar tabela no PostgreSQL ---
create_table_sql = """
CREATE TABLE IF NOT EXISTS aprovacoes_emprestimos (
    id SERIAL PRIMARY KEY,
    nome TEXT,
    cidade TEXT,
    renda NUMERIC(10,2),
    pontuacao_credito INTEGER,
    valor_emprestimo NUMERIC(10,2),
    anos_empregado INTEGER,
    pontos NUMERIC(5,2),
    emprestimo_aprovado BOOLEAN
);
"""

with engine.connect() as conn:
    print("🧹 Limpando tabela antes da nova carga...")
    conn.execute(text(create_table_sql))
    conn.execute(text("TRUNCATE TABLE aprovacoes_emprestimos RESTART IDENTITY;"))

# --- 9️⃣ Inserir novos dados ---
print("📥 Inserindo novos dados no PostgreSQL...")
df.to_sql("aprovacoes_emprestimos", engine, if_exists="append", index=False, chunksize=100)

print("🎯 Carga concluída com sucesso!")
print(f"✅ Regra aplicada: pontuacao_credito > 650 e renda > 50000 → emprestimo_aprovado = True")
