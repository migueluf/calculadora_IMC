
def imc ():
    peso = float(input("Insira o peso: "))
    altura = float(input("Insira a altura: "))
    imc = peso / (altura ** 2)

    if(imc < 18.5):
        print(f"Seu IMC é {imc:.2f}, você está abaixo do peso!")
    elif(imc <= 24.9):
        print("Peso normal")
    elif(imc <= 29.9):
        print("Sobrepeso")
    elif(imc <= 34.9):
        print("Obesidade grau 1")
    elif(imc <= 39.9):
        print("Obesidade grau 2")
    else:
        print("Obesidade grau 3")

def menu ():
    print("### Calculadora de IMC ###")
    controle = int(input("Selecione uma opção:\n1 - Calculo de IMC\n2 - Sair"))
    if(controle == 1):
        nome = input("Insira o nome: ")
        imc()
    else:
        exit()


while True:
    menu()