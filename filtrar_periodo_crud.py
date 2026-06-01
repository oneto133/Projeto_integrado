import psycopg2

def extracao_por_periodo(id_usuario, data_inicio, data_fim):
    conn = None
    cur = None
    resultado = []

    try:
        conn = psycopg2.connect(
            dbname = "postgres", 
            user = "postgres",
            password = "123456",
            host = "localhost"
        )

        cur = conn.cursor()

        cur.execute("""
            SELECT * FROM consultar_movimentacoes_por_periodo(%s, %s, %s)""", (id_usuario, data_inicio, data_fim))
        movimentacoes = cur.fetchall()

        for mov in movimentacoes:
            tipo = "Depósito" if mov[1] > 0 else "Saque"
            resultado.append({
                "id": mov[0],
                "tipo": tipo,
                "valor": float(mov[1]),
                "data": str(mov[2])
            })
        return resultado
    except Exception as e:
        return {"erro:" f" {e}"}
    
    finally:
        if conn: conn.close()
        if cur: cur.close()

if __name__ == "__main__":
        
    historico = extracao_por_periodo(1, '2026-05-03 00:00:00', '2026-05-03 23:59:59')
    print(historico)