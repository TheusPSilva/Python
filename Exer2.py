print("Informe o tempo gasto na viagem: ")
tempo=int(input())
print("Informe a velocidade media: ")
velocidade=int(input())
gasto=(tempo*velocidade)/12
print(f"A quantidade de combustivel gasta e: {gasto:.3f}")