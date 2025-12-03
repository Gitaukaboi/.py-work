def sumoflist(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

my_list = [2, 3, 5]
result = sumoflist(my_list)
print("Sum of the list:", result)