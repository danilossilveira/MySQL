import mysql.connector
id = input('ID:')
nome = input('Nome:')
idade= input('Idade:')
cpf = input('CPF:')
try:
    conexao = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Moises20@",
        database="estudos"
    )

    cursor = conexao.cursor()
    
    # Usar %s evita ataques de SQL Injection (segurança básica)
    comando = "INSERT INTO produtos (id,nome,idade,cpf) VALUES (%s, %s, %s, %s)"
    valores = (id,nome,idade,cpf)
    
    cursor.execute(comando, valores)

    
    
    conexao.commit() # ESSENCIAL para salvar no disco
    print(f"Sucesso! ID do registro: {cursor.lastrowid}")

except mysql.connector.Error as erro:
    print(f"Erro ao conectar ou inserir: {erro}")

finally:
    if conexao.is_connected():
        cursor.close()
        conexao.close()