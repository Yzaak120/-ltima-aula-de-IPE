vector = ["Computer", "Cellphone", "Ball", "Smartwatch"]
print(vector)

vector.pop()
# o pop ele é usado para remover um item item da pilha, se o pop não tiver um índice, ele remove o último item da lista, se eu colocar um -n ( um número qualquer), eu consigo remover o índice.

print(vector)
status = 0 
while status == 0 :
    statusPilha = input("1- Remover valor da pilha 2- Inserir o valor na pilha 3- Listar topo da pilha, insira qualquer outro")
if  statusPilha == "1":
    vector.pop()
    print(vector)
elif statusPilha == "2":
 vector.append(input("Digite o valor a ser  inserido na pilha"))
 print(vector)
elif statusPilha == "3":
 print(vector[-1])
else:
   status = int(input("Digite 1 para sair do programa e 0 para continuar no programa"))
print("Fim do programa")
    