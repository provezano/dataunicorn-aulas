-- Exemplo do exercício. Use na mesma sessão do SQLite que executou conversas.sql.
-- A junção gera duas linhas para R1. Compare com a visão para_conferir.
SELECT COUNT(*),
  COUNT(DISTINCT cliente),
  COUNT(pedido)
FROM respostas
JOIN contexto
  USING (id_resposta)
JOIN paginas_suspeitas
  USING (versao_pdf, pagina,
         extracao)
WHERE enviada = 1;
