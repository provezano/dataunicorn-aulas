-- Demonstração local. Execute com sqlite3 :memory: < conversas.sql
-- IDs, pedidos e histórico são fictícios. Nenhum dado pessoal é necessário.
-- Os prazos e o significado de "sem cobertura" vêm das tabelas e das
-- respostas guardadas em perguntas.csv. A repetição de R1 em R2 é simulada.
-- R3 negou a cobertura de 14 meses do cilindro (página 21, pergunta 2).
-- Todas as tabelas e a visão são temporárias, sem alterações permanentes.

CREATE TEMP TABLE paginas_suspeitas (
    versao_pdf TEXT, pagina INTEGER, extracao TEXT,
    PRIMARY KEY (versao_pdf, pagina, extracao)
);
INSERT INTO paginas_suspeitas VALUES
    ('serra-azul-2024', 27, 'comum'),
    ('serra-azul-2024', 21, 'comum'),
    ('boa-parada-2024', 3, 'comum');

-- O registro da resposta guarda somente o pedido disponível naquele momento.
-- A ocorreu na página do produto. O pedido P1 ainda não existia.
CREATE TEMP TABLE mensagens (
    id_resposta TEXT PRIMARY KEY, conversa TEXT, cliente TEXT,
    pedido TEXT, peca TEXT, uso TEXT, resposta TEXT, enviada INTEGER
);
INSERT INTO mensagens VALUES
    ('R1', 'A', 'C1', NULL, 'Bandeja de suspensão',     'frota', '20 meses', 1),
    ('R2', 'B', 'C1', 'P1', 'Bandeja de suspensão',     'frota', '20 meses', 1),
    ('R3', 'C', 'C2', NULL, 'Cilindro mestre de freio', 'frota', 'sem cobertura', 1),
    ('R4', 'D', 'C3', NULL, 'Vela de ignição',          'frota', 'sem cobertura', 1),
    ('R5', 'E', 'C4', NULL, 'Bandeja de suspensão',     'frota', 'sem cobertura', 1),
    ('R6', 'F', 'C5', NULL, 'Bandeja de suspensão',     'frota', '20 meses', 0);

-- Na segunda-feira o atendimento conferiu o print, o item e o pedido.
-- A associação usa o ID da resposta conferida. Apenas o ID do cliente não
-- identifica o pedido certo se ele tiver feito mais de uma compra.
CREATE TEMP TABLE vinculos_conferidos (
    id_resposta TEXT PRIMARY KEY, pedido TEXT NOT NULL
);
INSERT INTO vinculos_conferidos VALUES ('R1', 'P1');

-- A visão para a investigação preserva o registro original.
CREATE TEMP VIEW respostas AS
SELECT m.id_resposta, m.conversa, m.cliente, COALESCE(m.pedido, v.pedido) AS pedido,
       m.peca, m.uso, m.resposta, m.enviada
FROM mensagens AS m
LEFT JOIN vinculos_conferidos AS v ON m.id_resposta = v.id_resposta;

-- Um registro por trecho que realmente entrou no prompt.
-- A busca poderia ter recuperado outros trechos que ficaram de fora.
CREATE TEMP TABLE contexto (
    id_resposta TEXT, trecho INTEGER, versao_pdf TEXT, pagina INTEGER, extracao TEXT,
    PRIMARY KEY (id_resposta, trecho)
);
INSERT INTO contexto VALUES
    ('R1', 1, 'serra-azul-2024', 27, 'comum'),
    ('R1', 2, 'serra-azul-2024', 27, 'comum'),
    ('R2', 1, 'serra-azul-2024', 27, 'comum'),
    ('R3', 1, 'serra-azul-2024', 21, 'comum'),
    ('R4', 1, 'boa-parada-2024',  3, 'comum'),
    ('R5', 1, 'serra-azul-2024', 27, 'layout'),
    ('R6', 1, 'serra-azul-2024', 27, 'comum');

-- Uma resposta aparece uma vez, mesmo se usar dois trechos da página.
-- Incluímos duas situações para testar os filtros da consulta:
-- E usou outra versão da extração. A resposta F nunca chegou ao cliente,
-- por isso F não está entre as 32 conversas da planilha.
CREATE TEMP VIEW para_conferir AS
SELECT r.id_resposta, r.conversa, r.cliente, r.pedido,
       r.peca, r.uso, r.resposta
FROM respostas AS r
WHERE r.enviada = 1 AND EXISTS (
    SELECT 1
    FROM contexto AS c
    JOIN paginas_suspeitas AS p
      ON p.versao_pdf = c.versao_pdf
     AND p.pagina = c.pagina
     AND p.extracao = c.extracao
    WHERE c.id_resposta = r.id_resposta
)
ORDER BY r.id_resposta;

SELECT * FROM para_conferir;

-- Etapa posterior à triagem. A equipe consultou cada catálogo e o pedido
-- quando existia. Neste exemplo, todas as perguntas têm uso de frota.
-- O texto foi normalizado para esta demonstração.
CREATE TEMP TABLE conferencia (id_resposta TEXT PRIMARY KEY, esperado TEXT);
INSERT INTO conferencia VALUES
    ('R1', 'sem cobertura'), ('R2', 'sem cobertura'),
    ('R3', '14 meses'), ('R4', 'sem cobertura');

-- Casos sem conferência ficam pendentes. Uma conversa ou um cliente
-- pode aparecer mais de uma vez. COUNT(DISTINCT pedido) ignora NULL.
SELECT COUNT(*) AS respostas_revisar,
       SUM(CASE WHEN v.esperado IS NULL THEN 1 ELSE 0 END) AS pendentes,
       SUM(CASE WHEN r.resposta <> v.esperado THEN 1 ELSE 0 END) AS respostas_erradas,
       COUNT(DISTINCT CASE WHEN r.resposta <> v.esperado THEN r.conversa END) AS conversas_com_erro,
       COUNT(DISTINCT CASE WHEN r.resposta <> v.esperado THEN r.cliente END) AS clientes_com_erro,
       COUNT(DISTINCT CASE WHEN r.resposta <> v.esperado THEN r.pedido END) AS pedidos_associados
FROM para_conferir AS r
LEFT JOIN conferencia AS v ON r.id_resposta = v.id_resposta;
