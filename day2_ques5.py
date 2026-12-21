row=int(input("r:"))
col=int(input("c:"))
num=int(input("num:"))

total=row*col
if (num>row) and (num<=row+row):
    print("it is mango tree")
elif (num<=total-row) and (num>total-row-row):
    print("it is a mango tree")
else:
    print("not a mango tree")        
