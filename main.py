continuar = "s"

# Laço while controla se o pograma continuára executando
while continuar.lower() == "s":

    numero = int(input("Digite o número inteiro: "))

    print(f"\nTabuada do {numero}:")

    # Laço que gera a tabuada do 1 a 11
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")
    
    continuar = input("\nDeseja ver outra tabuada? (s/n): ")

print("Pograma encerrado. Até logo!")