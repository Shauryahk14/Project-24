#List comprehension
num = int(input("enter a number: "))
odd = [i for i in range(1,num+1) if i % 2 != 0]
even = [i for i in range(1,num+1) if i % 2 == 0]
print("the odd numbers are", odd)
print("the even numbers are", even)