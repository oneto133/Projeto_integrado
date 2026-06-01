import psycopg2

def consulta_saldo_id(id):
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

        cur.execute("SELECT saldo FROM conta WHERE id = (%s)", (id,))

        saldo = cur.fetchall()

        return saldo[0][0]
    
    except Exception as e:
        return f"{e}"

    finally:
        if conn: conn.close()
        if cur: cur.arraysize

def ajuste_saldo(id, valor):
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

        cur.execute("UPDATE conta SET saldo = (%s) WHERE id = (%s)", (valor, id))

        saldo = cur.fetchall()

        return saldo[0][0]
    
    except Exception as e:
        return f"{e}"
    
    finally:
        if conn: conn.close()
        if cur: cur.arraysize