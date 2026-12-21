num=int(input("num:"))
sum=0

for i in range(1,num):
    if num%i==0:
         sum=sum+i

if (sum==num):
    print("It is a perfect number")
else:
    print("it is not a perfect number")            