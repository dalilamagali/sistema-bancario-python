#deposito
#saque
#extrato

#depositar numeros positivos
#depositos armazenados em variavel e exibidos na operação de extrato
#permitir 3 saques diarios de R$ 500 (se usuario tentar e não tiver dinheiro em conta, aparece menagem)
#todos os saques depositados em uma variavel e exibidos na operação extrato
#extrato deve listar todos os depositos e saques. No fim da listagem, exibir saldo atual
#formato R$ xxx.xx,


menu = """
1 - Depositar
2 - Sacar
3 - Extrato
0 - Sair
    """

saldo = 0
limite = 500
numero_saques = 0
numero_depositos = 0
extrato = []

    
def depositar(valor):
    while valor <= 0:
        print("Digite um valor maior do que 0")
        valor = int(input("Qual valor desej depositar? "))
    global saldo
    saldo = saldo + valor
    extrato.append(f"deposito R$ {valor}")
    print("Valor depositado!")

def sacar(valor):
    while valor > 500:
        print("O limite maximo para saque é de R$ 500")
        valor = int(input("Qual valor deseja sacar? "))
    global saldo
    while valor > saldo:
        print("Não tem saldo suficiente")
        valor = int(input("Qual valor deseja sacar? "))
    global numero_saques
    if numero_saques == 3:
        print("Não foi possivel realizar o saque. Limite de saques diarios alcanzado.")
    if numero_saques < 3:
        saldo = saldo - valor
        numero_saques = numero_saques + 1 
        extrato.append(f"saque R$ {valor}")
        print("Saque realizado com sucesso!")

def mostrar_extrato():
    if len(extrato) == 0:
        print("Não existem mopvimentações.")
    else:
        for i in extrato:
                print(i)
    print(f"Saldo atual: R$ {saldo}")


while True:
    print(menu)
    opcao = int(input("Qual operação deseja realizar? "))
    if opcao == 1:
        valor_deposito = int(input("Qual valor deseja depositar? "))
        depositar(valor_deposito)
        

    if opcao == 2:
        valor_saque = int(input("Qual valor deseja sacar? "))
        sacar(valor_saque)
       
            
    if opcao == 3:
        mostrar_extrato()
    
    if opcao == 0:
        print("Obrigado por utilizar nosso serviço!")
        break
        
    
