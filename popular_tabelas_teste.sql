-- Insere um usuário de teste com id=1
INSERT INTO users (id, email, username, full_name, hashed_password, user_type, is_active, is_verified, created_at)
VALUES (1, 'teste@teste.com', 'teste', 'Usuário Teste', 'senha_hash', 'hospede', TRUE, FALSE, CURRENT_TIMESTAMP)
ON CONFLICT (id) DO NOTHING;

-- Insere um hotel de teste com id=1
INSERT INTO hoteis (id, nome, endereco, telefone, email, cnpj, desconto_percentual, is_active, created_at)
VALUES (1, 'Hotel Teste', 'Rua Teste, 123', '11999999999', 'hotel@teste.com', '12345678000199', 0, TRUE, CURRENT_TIMESTAMP)
ON CONFLICT (id) DO NOTHING;
