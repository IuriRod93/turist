import sqlite3

# Caminho do banco
DB_PATH = 'c:/Users/delic/Desktop/Projetos/Turist/turist.db'

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# 1. Listar todos os usuários
print('Usuários:')
cursor.execute('SELECT id, username FROM users')
for row in cursor.fetchall():
    print(f'ID: {row[0]} | Username: {row[1]}')

# 2. Listar todos os anúncios e seus criadores
print('\nAnúncios:')
cursor.execute('SELECT id, titulo, guia_id FROM anuncios')
for row in cursor.fetchall():
    print(f'ID: {row[0]} | Título: {row[1]} | guia_id: {row[2]}')


# Correção automática dos anúncios conforme solicitado
print('\nCorrigindo anúncios...')
cursor.execute("UPDATE anuncios SET guia_id = 1 WHERE id = 1")  # Anúncio ID 1 para usuário ID 1
cursor.execute("UPDATE anuncios SET guia_id = 4 WHERE id = 3")  # Anúncio ID 3 para usuário ID 4
conn.commit()
print('Anúncios corrigidos!')
conn.close()
print('Pronto!')
