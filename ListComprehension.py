num = int(input("Enter a number: "))
odd_numbers = [i for i in range(num) if i % 2 != 0]
print("Odd numbers list:", odd_numbers)

fruits = ["apple", "banana", "mango", "orange"] 
capitalized_fruits = [fruit.capitalize() for fruit in fruits]
print("Capitalized fruits list:", capitalized_fruits)