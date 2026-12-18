
i=1
while i<=10:
    print(i)
    i+=1
    
# Reverse 

n =10
while n >=1:
    print(n)
    n-=1
    
# Ask user until valid number

num =""
while not num.isnumeric():
    num = input("Enter any value : ")
    
print(f" {num} is a Valid Number")