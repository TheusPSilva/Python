print("Informe 3 valores: ")
A,B,C=map(int,input().split())
if(A>B and A>C):
    print(f"O maior valor e {A}")
elif(B>A and B>C):
    print(f"O maior valor e {B}")
elif(C>A and C>B):
    print(f"O maior valor e {C}")
else:
    print("Os valores sao iguais")
    
print("Informe 3 valores: ")
A,B,C=map(int,input().split())
maior=max(A,B,C)
print(f"O maior valor e {maior}")