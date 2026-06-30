
def selection(A,n):
    for i in range(n-1):
        min=i
        for j in range(i+1,n):
            if(A[j]<A[min]):
                min=j
        if(min!=i):
            aux=A[i]
            A[i]=A[min]
            A[min]=aux
             
    return A


A=[2,34,12,33,5,3,99,1,2,4,6,8,10,1000,33,22,11,0,0]
n=len(A)
R=selection(A,n)
print(R)