DROP DATABASE IF EXISTS jogos_db;
CREATE DATABASE jogos_db;
USE jogos_db;

-- TABELA USUARIOS
CREATE TABLE usuarios (
    email VARCHAR(255) PRIMARY KEY NOT NULL,
    nome VARCHAR(255) NOT NULL,
    senha VARCHAR(255) NOT NULL,
    foto VARCHAR(255),
    is_admin BOOLEAN DEFAULT FALSE,
    reset_token VARCHAR(255) DEFAULT NULL
);

-- TABELA CATEGORIAS
CREATE TABLE categorias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL
);

-- TABELA DESENVOLVEDORAS
CREATE TABLE desenvolvedoras (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(255) NOT NULL
);

-- TABELA JOGOS
CREATE TABLE jogos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    dataLancamento VARCHAR(30) NOT NULL,
    genero VARCHAR(100) NOT NULL,
    sinopse VARCHAR(1000) NOT NULL,
    plataformas VARCHAR(255) NOT NULL,
    imagem VARCHAR(255),
    categoria_id INT,
    tag_lancamento BOOLEAN DEFAULT FALSE,
    tag_destaque BOOLEAN DEFAULT FALSE,
    tag_promocao BOOLEAN DEFAULT FALSE,
    status ENUM('pendente', 'aprovado', 'rejeitado') DEFAULT 'pendente',
    tipo ENUM('SinglePlayer', 'Multiplayer') NOT NULL,
    duracao_media INT,
    max_jogadores INT,
    modo_online VARCHAR(255)
);

-- TABELA DE RELACIONAMENTO JOGOS <-> DESENVOLVEDORAS
CREATE TABLE jogos_desenvolvedoras (
    jogo_id INT NOT NULL,
    desenvolvedora_id INT NOT NULL,
    PRIMARY KEY (jogo_id, desenvolvedora_id)
);

-- TABELA COMENTARIOS
CREATE TABLE comentarios (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    jogo_id       INT NOT NULL,
    usuario_email VARCHAR(255) NOT NULL,
    texto         TEXT NOT NULL,
    criado_em     DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- FOREIGN KEYS
ALTER TABLE jogos
ADD CONSTRAINT fk_categoria FOREIGN KEY (categoria_id) REFERENCES categorias(id);

ALTER TABLE jogos_desenvolvedoras
ADD CONSTRAINT fk_jogo FOREIGN KEY (jogo_id) REFERENCES jogos(id);

ALTER TABLE jogos_desenvolvedoras
ADD CONSTRAINT fk_desenvolvedora FOREIGN KEY (desenvolvedora_id) REFERENCES desenvolvedoras(id);

ALTER TABLE comentarios
ADD CONSTRAINT fk_comentario_jogo FOREIGN KEY (jogo_id) REFERENCES jogos(id) ON DELETE CASCADE;

ALTER TABLE comentarios
ADD CONSTRAINT fk_comentario_usuario FOREIGN KEY (usuario_email) REFERENCES usuarios(email) ON DELETE CASCADE;

-- DADOS INICIAIS: CATEGORIAS
INSERT INTO categorias(nome) VALUES ('Ação');
INSERT INTO categorias(nome) VALUES ('Corrida');
INSERT INTO categorias(nome) VALUES ('RPG');
INSERT INTO categorias(nome) VALUES ('Aventura');
INSERT INTO categorias(nome) VALUES ('Esporte');
INSERT INTO categorias(nome) VALUES ('Tiro');

-- DADOS INICIAIS: DESENVOLVEDORAS
INSERT INTO desenvolvedoras(nome) VALUES ('Sony Santa Monica');
INSERT INTO desenvolvedoras(nome) VALUES ('Electronic Arts');
INSERT INTO desenvolvedoras(nome) VALUES ('Rockstar Games');

-- DADOS INICIAIS: JOGOS
INSERT INTO jogos(nome, dataLancamento, genero, sinopse, plataformas, imagem, categoria_id, status, tipo, duracao_media)
VALUES ('God of War Ragnarok', '2022-11-09', 'rpg',
        'God of War Ragnarok segue Kratos e seu filho adolescente, Atreus, tentando impedir a batalha profetizada que destruirá o mundo, enquanto enfrentam o rigoroso inverno Fimbulwinter e a furia de deuses nordicos como Thor e Freya.',
        'PC, Xbox, PlayStation', 'static/uploads/jogos/god of war.jpg', 1, 'aprovado', 'SinglePlayer', 60);

INSERT INTO jogos(nome, dataLancamento, genero, sinopse, plataformas, imagem, categoria_id, status, tipo, max_jogadores, modo_online)
VALUES ('Need for Speed Unbound', '2022-12-02', 'corrida',
        'Need for Speed Unbound traz corridas de rua ilegais em um estilo visual unico que mistura realismo com arte urbana.',
        'PC, Xbox, PlayStation', 'static/uploads/jogos/need for speed.jpg', 2, 'aprovado', 'Multiplayer', 24, 'Online');

INSERT INTO jogos(nome, dataLancamento, genero, sinopse, plataformas, imagem, categoria_id, status, tipo, duracao_media)
VALUES ('GTA 6', '2026-01-01', 'acao',
        'Grand Theft Auto VI leva os jogadores de volta a Vice City com uma narrativa moderna focada no crime e mundo aberto.',
        'PC, Xbox, PlayStation', 'static/uploads/jogos/gta6.jpg', 1, 'aprovado', 'SinglePlayer', 100);

-- RELACIONAMENTOS JOGOS <-> DESENVOLVEDORAS
INSERT INTO jogos_desenvolvedoras(jogo_id, desenvolvedora_id) VALUES (1, 1); -- God of War -> Sony Santa Monica
INSERT INTO jogos_desenvolvedoras(jogo_id, desenvolvedora_id) VALUES (2, 2); -- NFS -> EA
INSERT INTO jogos_desenvolvedoras(jogo_id, desenvolvedora_id) VALUES (3, 3); -- GTA 6 -> Rockstar

UPDATE usuarios SET is_admin = TRUE WHERE email = 'lucashenrique3702@gmail.com';
