a=int(input("enter the number:"))
b=0
for i in range(1,a//2+1):
    if a%i==0:
        b+=1
if b==1:
    print(" number is prime")
else:
    print("number is not prime")