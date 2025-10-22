def linear_search(arr, num):
    for i in range(len(arr)):
        if arr[i] == num:
            return i  
    return -1  

arr = list(map(int, input("Введіть числа масиву через пробіл: ").split()))

num = int(input("Введіть число для пошуку: "))

pos = linear_search(arr, num)

if pos != -1:
    print(f"Елемент знайдено на позиції {pos}")
else:
    print(f"Елемент не знайдено в масиві")

input()
