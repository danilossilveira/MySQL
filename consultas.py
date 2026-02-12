import mysql.connector
try:
    conexao = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Moises20@",
        database="estudos"
    )


    

    
    
    select = "SELECT * FROM tabela"

    mycursor = conexao.cursor()

    mycursor.execute(select)

    myresult = mycursor.fetchall()

    for linha in myresult:
        id = linha[0]
        nome = linha[1]
        idade = linha[2]
        cpf = linha[3]
        print(f'''
ID: {id}
Nome: {nome}
Idade: {idade}
CPF: {cpf}
''')


    conexao.commit() # ESSENCIAL para salvar no disco
    print(f"Sucesso! ID do registro: {mycursor.lastrowid}")

except mysql.connector.Error as erro:
    print(f"Erro ao conectar ou inserir: {erro}")

finally:
    if conexao.is_connected():
        mycursor.close()
        conexao.close()
