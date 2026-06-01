import psycopg2

def movimentar(id_conta, valor):

    conn = None
    cur = None

    try:
        conn = psycopg2.connect("dbname=postgres user=postgres password=123456 host=localhost")
        cur = conn.cursor()

        cur.execute("CALL registrar_movimentacao(%s, %s)", (id_conta, valor))

        conn.commit()   
        print("Movimentação realizada com sucesso")

    except Exception as e:
        print(f"Erro {e}")

    finally:
        cur.close()
        conn.close()

if __name__ == "__main__":
    
    movimentar(1, -30)
