# marks = float(input("Enter the student's marks: "))

# if marks >= 90:
#     grade = 'A'
# elif marks >= 80:
#     grade = 'B'
# elif marks >= 70:
#     grade = 'C'
# elif marks >= 60:
#     grade = 'D'
# else:
#     grade = 'F'

# print(f"The student's grade is: {grade}")


#factorial of a number using while loop
# num = int(input("Enter a positive integer: "))
# factorial = 1
# current_num = num

# while current_num > 0:
#     factorial *= current_num
#     current_num -= 1

# print(f"The factorial of {num} is {factorial}")

#Program to reverse a string and count the number of vowels
# text = input("Enter a string: ")

# # Reversing the string using slicing
# reversed_text = text[::-1]

# # Counting vowels
# vowels = "aeiouAEIOU"
# vowel_count = 0

# for char in text:
#     if char in vowels:
#         vowel_count += 1

# print(f"Reversed string: {reversed_text}")
# print(f"Number of vowels: {vowel_count}")

#Program to take 5 numbers in a list and print sum, average, maximum, and minimum
numbers = []

# Taking 5 inputs from the user
# for i in range(5):
#     num = float(input(f"Enter number {i+1}: "))
#     numbers.append(num)

# # Calculating values
# total_sum = sum(numbers)
# average = total_sum / len(numbers)
# max_val = max(numbers)
# min_val = min(numbers)

# print(f"Sum: {total_sum}")
# print(f"Average: {average}")
# print(f"Maximum: {max_val}")
# print(f"Minimum: {min_val}")

# Create a list of even numbers from 1 to 20 using list comprehension
# List comprehension: [expression for item in iterable if condition]
even_numbers = [x for x in range(1, 21) if x % 2 == 0]

print("Even numbers from 1 to 20:", even_numbers)