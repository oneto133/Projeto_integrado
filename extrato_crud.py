import psycopg2

def extrato(id_usuario):
    conn = None
    cur = None

    try:
        conn = psycopg2.connect(
            dbname="postgres",
            user="postgres",
            password="123456",
            host="localhost"
        )

        cur = conn.cursor()

        cur.execute("SELECT * FROM consultar_ultimas_movimentacoes(%s)", (id_usuario,))

        movimentacoes = cur.fetchall()
        resultado = []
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
        return {"erro": f"erro ao consultar {e}"}
    

    finally:
        if conn: conn.close()
        if cur: cur.close()

print(extrato(1))

