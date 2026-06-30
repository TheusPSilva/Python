

def insert_sort(A,n):
    for i in range(n):
        k=A[i]
        j=i-1
        while(j>=0 and A[j]>k):
            A[j+1]=A[j]
            j=j-1
        A[j+1]=k
    return A

A=[2,34,12,33,5,3,99,1,2,4,6,8,10]
n=len(A)
R=insert_sort(A,n)
print(R)