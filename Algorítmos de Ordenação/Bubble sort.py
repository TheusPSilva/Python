def bubble(A,n):
    for i in range(n-1):
        trocou=False
        for j in range(n-i-1):
            if(A[j]>A[j+1]):
                aux=A[j]
                A[j]=A[j+1]
                A[j+1]=aux
                trocou=True
        if(trocou==False):
            break
    
    return A

A=[2,34,12,33,5,3,99,1,2,4,6,8,10]
n=len(A)
R=bubble(A,n)
print(R)