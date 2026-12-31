-- Oito pedidos de sete pessoas. Execute a consulta inteira no BigQuery (GoogleSQL).
WITH pedidos AS (
  SELECT 1 AS pedido, 'cli_001' AS cliente, 'treino' AS grupo UNION ALL
  SELECT 2, 'cli_002', 'treino' UNION ALL
  SELECT 3, 'cli_003', 'treino' UNION ALL
  SELECT 4, 'cli_004', 'treino' UNION ALL
  SELECT 5, 'cli_005', 'treino' UNION ALL
  SELECT 6, 'cli_004', 'teste' UNION ALL
  SELECT 7, 'cli_006', 'teste' UNION ALL
  SELECT 8, 'cli_007', 'teste'
)
SELECT cliente FROM pedidos WHERE grupo = 'treino'
INTERSECT DISTINCT
SELECT cliente FROM pedidos WHERE grupo = 'teste';
