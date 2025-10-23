random_number = int(input("Please enter a random number: "))
sum_of_number = 0
for i in reversed(range(1, random_number)):
    sum_of_number = i + sum_of_number
    
print(sum_of_number)

