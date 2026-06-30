print("Informe a populacao de duas cidades: ")
a,b=map(float,input().split())
print("Informe a taxa de crescimento anual: ")
ta,tb=map(int,input().split())
tempo=0
while(a<=b and tempo<=100):
    a=a+a*(ta/100)
    b=b+b*(tb/100)
    tempo+=1
if(tempo<=100):
    print(f"Tempo gasto: {tempo}")
else:
    print("Mais de um seculo")

