numbers = [12, 5, 8, 21, 3, 17, 9]
even_numbers = []
odd_sum = 0
largest = numbers[0]

for number in numbers:
    if number > largest:
        largest = number

    if number % 2 == 0:
        even_numbers.append(number)
    else:
        odd_sum = odd_sum + number
print("Even numbers are =", even_numbers)
print("Sum of odd numbers =", odd_sum)
print("Largest number =", largest)


print("even numbers =",even_numbers)
print("sum of odd numbers =",odd_sum)
print("largest number is=",largest)
