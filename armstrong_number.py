num=int(input("num:"))
temp=num
power=len(str(num))
sum=0

while(num>0):
    digit=num%10
    sum=sum+digit**power
    num=num//10

if (sum==temp):
    print("it is an Armstrong number")  
else:
    print("Not an armstrong number")      
 