a = [[0], [0]]
b = a[:] 
b[0].append(1)
print(a, b)



def find_max(numbers):
    if len(numbers)==0:
        return None

    maximum = numbers[0]

    for num in numbers:
        if num > maximum:
            maximum = num

    return maximum

print(find_max([10,25,7,40,15]))
print(find_max([]))