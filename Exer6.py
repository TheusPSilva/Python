def fibo(n):
    if(n<=2):
        return(1)
    return fibo(n-1)+fibo(n-2)

n=0
lista=[]
while(n!=-1):
    print("Informe um valor n: ")
    n=int(input())
    resultado=fibo(n)
    lista.append(resultado)
    print("sequencia: ",resultado)
print(lista)