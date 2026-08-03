import math

##设A为m*n矩阵，B为n*p矩阵
def inputMatrix():
    a=int(input("请输入行数m:"))
    b=int(input("请输入列数n:"))
    matrix=[]
    for i in range(a):
        nums=input(f"请输入第{i+1}行：").split()
        row=[]
        for j in range(b):
             row.append((int)(nums[j]))
        matrix.append(row)
    return matrix

def multiply(A, B):
    c=[[0]*len(B[0]) for _ in range(len(A))]
    for i in range(len(A)):
        for j in range(len(B[0])):
            total=0
            for k in range(len(A[0])):
                total+=A[i][k]*B[k][j]

            c[i][j]=total
    return c

def mean(A):
    total=0
    count=0
    for i in range(len(A)):
        for j in range(len(A[0])):
            total+=A[i][j]
            count+=1
    return total/count

def variance(A):
    average=mean(A)
    sum_square=0
    count=0
    for i in range(len(A)):
        for j in range(len(A[0])):
            sum_square+=(A[i][j]-average)**2
            count+=1
    return sum_square/count
    
def similarity(A, B):
    dot=0
    sumA=0
    sumB=0
    for i in range(len(A)):
        for j in range(len(A[0])):
            dot+=A[i][j]*B[i][j]
            sumA+=A[i][j]**2
            sumB+=B[i][j]**2
    return dot/(math.sqrt(sumA)*math.sqrt(sumB))


A = inputMatrix()
B = inputMatrix()
print(multiply(A,B))
print(mean(A))
print(variance(A))
print(similarity(A,B))