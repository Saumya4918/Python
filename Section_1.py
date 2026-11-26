# Print all even numbers from 1 to 20
for i in range(1,21):
    if i % 2 == 0:
        print(i)

# Print all odd numbers from 1 to 20
for j in range(1,21):
    if j % 2 != 0:
        print(j)

# Print multiples of 5 from 5 to 50
for a in range(1,11):
        print(a*5)        

# Find the sum of numbers from 1 to 10
sum=0
for i in range(1,11):
     sum+=i
print(sum)             

# Print the sum of even numbers from 1 to 100
num=0
for i in range(1,101):
     if i % 2 ==0:
          num+=i
print(num)          

# Print the sum of odd numbers from 1 to 100
sum=0
for i in range(1,101):
     if i % 2 != 0:
          sum+=i
print(sum)

# Print the multiplication table of 7
for i in range(1,11):
     print('7','*',i,'=',i*7)

# Take the number from the user and print is multiplication table.
a=int(input('Enter a number:'))
for i in range (1,11):
     print(a,'*',i,'=',a*i)  

# Print a number from 1 to 100 that are divisible by both 3 and 5.
for i in range(1,101):
     if i % 3 ==0:
          if i % 5 ==0:
               print(i) 

#Count even and odd numbers between 1 to 50
count_even=0
count_odd=0
for i in range(1,51):
               if i % 2 == 0:
                  count_even += 1
               else:
                  count_odd +=1
print("Count of even numbers=", count_even)
print("Count of odd numbers=", count_odd)

#Print the elements of a list in reverse order data
Data=[11,22,33,44,55]    
for i in range(len(Data)-1,-1,-1):
     print(Data[i])

#Find the largest number in a list using for loop

               
               
               

                   
     
        