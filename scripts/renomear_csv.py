import pandas as pd
import psycopg2

# Ler CSV
df = pd.read_csv('data/raw/emprestimos_exemplo.csv')

# Traduzir nomes das colunas
df = df.rename(columns={
    'name': 'nome',
    'city': 'cidade',
    'income': 'renda',
    'credit_score': 'pontuacao_credito',
    'loan_amount': 'valor_emprestimo',
    'years_employed': 'anos_empregado',
    'points': 'pontos',
    'loan_approved': 'emprestimo_aprovado'
})

# Salvar arquivo processado
df.to_csv('data/processed/emprestimos_traduzidos.csv', index=False)

# Enviar para PostgreSQL
conn = psycopg2.connect(
    dbname='emprestismo',
    user='SEU_USUARIO',
    password='SUA_SENHA',
    host='localhost',
    port='5432'
)
cur = conn.cursor()
for _, row in df.iterrows():
    cur.execute(
        """
        INSERT INTO emprestimos (
            nome, cidade, renda, pontuacao_credito, valor_emprestimo,
            anos_empregado, pontos, emprestimo_aprovado
        ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            row['nome'], row['cidade'], row['renda'], row['pontuacao_credito'],
            row['valor_emprestimo'], row['anos_empregado'], row['pontos'], row['emprestimo_aprovado']
        )
    )
conn.commit()
cur.close()
conn.close()