def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid  
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1  


arr = list(map(int, input("Введіть ВІДСОРТОВАНИЙ масив через пробіл: ").split()))
num = int(input("Введіть число для пошуку: "))
result = binary_search(arr, num)
if result != -1:
    print(f"Елемент  знайдено на позиції {result}")
else:
    print(f"Елемент не знайдено в масиві")
input()

