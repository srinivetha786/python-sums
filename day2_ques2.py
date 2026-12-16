print("fibonacci series")

num = int(input())
a=0
b=1
for i in range(0,num+1):
    print(a,end=" ")
    c=a+b
    a=b
    b=c
         