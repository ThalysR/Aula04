'''
Escreva um algoritimo em Python que leia uma opção escolhida pelo usuário e faça
as seguintes rotinas:
1 - Escolha um número diga se é par ou ímpar
2 - Escolha dois valores e diga quem é o maior entre eles
ou se são iguais.
3 - Escolha um valor e calcule o dobro mostrando o reusltado para o usuário.
'''
print("Título - Opções com dois inputs")

num = int(input("Digite um número: "))
num2 = int(input("Digite o segundo número: "))

print("1 - Par ou ímpar")
print("2 - Escolha dois valores e diga quem é o maior entre eles ou se são iguais.")
print("3 - Escolha um valor e calcule o dobro mostrando o reusltado para o usuário.")

op = input("Escolha uma opção: ")

match op:
    case "1":
        print("1 - Par ou ímpar")
        if num %2 == 0:
            print(f"{num} é par.")
        else:
            print(f"{num} é ímpar.")

    case "2":
        print("2 - Comparar números")
        if num > num2:
            print(f"{num} é maior que {num2}.")
        elif num < num2:
            print(f"{num} é menor que {num2}.")
        else:
            print(f"{num} é igual a {num2}.")
        
    case "3":
        print("3 - Calcule o dobro")
        num = print(f"1° - {num} Seu dobro é: {num * 2}")
        num2 = print(f"2° - {num2} Seu dobro é: {num2 * 2}")
            
    case _:
        print("Opção inválida!")   