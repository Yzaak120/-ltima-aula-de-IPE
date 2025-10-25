import mysql.connector

config_conexao = {
"host": "localhost",
"user": "root",
"password": "1234",
"database": "bd_python"
}

try: 
 conexao = mysql.connector.connect(**config_conexao)
 
 if conexao.is_connected():
     print("Conexão com o BD establecida")
     curso= conexao.cursor()
     opcao = input("Selecione uma opção: \n 1- INSERIR \n 2- EDITAR \n 3- EXCLUIR \n 4- LISTAR\n 5- SAIR")

 if opcao == 1:
     rm = int(input("Insira o RM do aluno"))
     nome = int(input("Insira o nome do aluno"))
     idade = int(input("Insira o idade do aluno"))
     curso = int(input("Insira o curso do aluno"))
     sql = f"insert into tb_aluno values ({rm}, {nome}, {idade}, {curso});"
 cursor.execute(sql)
 print("Executado com sucesso")


except mysql.connector.Error as erro:
 print(f"Erro ao conectar ao BD: {erro}")







# O que é uma chave primária - Um atributo ele é único, e não nulo (Não é um espaço vazio)