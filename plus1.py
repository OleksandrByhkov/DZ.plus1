def add_one(some_list):
    number = int(''.join(map(str, some_list)))
    number += 1
    return list(map(int, str(number)))

print(add_one([9, 9, 9]))
print(add_one([1, 2, 3, 4]))
print(add_one([0]))
print(add_one([9]))