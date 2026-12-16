num1=int(input("num1"))
num2=int(input("num2"))
sum1=0
sum2=0
for i in range(1,num1+1):
    if num1%i==0:
        sum1=sum1+i
for j in range(1,num2+1):
    if num2%j==0:
        sum2=sum2+j

if(sum1/num1)==(sum2/num2):
    print("Friendly Numbers")
else:
    print("Not Friendly Numbers")               