def binary_search(arr, target):

    # Двійковий пошук для відсортованого масиву з дробовими числами.
    # Повертає кортеж (кількість_ітерацій, верхня_межа) де:
    # - кількість_ітерацій: кількість ітерацій, потрібних для пошуку
    # - верхня_межа: найменший елемент, який є більшим або рівним заданому значенню
    #   (або None, якщо такого елемента немає)

    left = 0
    right = len(arr) - 1
    iterations = 0
    upper_bound = None
    
    while left <= right:
        iterations += 1
        mid = left + (right - left) // 2
        
        # Збільшуємо точність для дробових чисел
        if abs(arr[mid] - target) < 1e-10:
            # Знайшли точне співпадіння
            upper_bound = arr[mid]
            return (iterations, upper_bound)
        
        if arr[mid] < target:
            left = mid + 1
        else:
            # arr[mid] >= target
            upper_bound = arr[mid]  # Потенційна верхня межа
            right = mid - 1
    
    # Якщо не знайшли точного співпадіння
    # upper_bound вже має значення (якщо ми знайшли елемент >= target)
    # або залишається None, якщо всі елементи менші за target
    
    return (iterations, upper_bound)


# Тестування функції
def test_binary_search():
    # Точне співпадіння
    arr1 = [1.1, 2.2, 3.3, 4.4, 5.5, 6.6, 7.7, 8.8, 9.9]
    target1 = 5.5
    result1 = binary_search(arr1, target1)
    print(f"Точне співпадіння:")
    print(f"Масив: {arr1}")
    print(f"Шукаємо: {target1}")
    print(f"Результат: {result1}")
    print(f"Очікуваний upper_bound: 5.5")
    print()
    
    # Немає точного співпадіння, знаходимо верхню межу
    arr2 = [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5]
    target2 = 3.2
    result2 = binary_search(arr2, target2)
    print(f"Верхня межа:")
    print(f"Масив: {arr2}")
    print(f"Шукаємо: {target2}")
    print(f"Результат: {result2}")
    print(f"Очікуваний upper_bound: 3.5")
    print()
    
    # Ціль більша за всі елементи
    arr3 = [1.0, 2.0, 3.0, 4.0]
    target3 = 5.0
    result3 = binary_search(arr3, target3)
    print(f"Ціль більша за всі елементи:")
    print(f"Масив: {arr3}")
    print(f"Шукаємо: {target3}")
    print(f"Результат: {result3}")
    print(f"Очікуваний upper_bound: None")
    print()
    
    # Ціль менша за всі елементи
    arr4 = [10.0, 20.0, 30.0, 40.0]
    target4 = 5.0
    result4 = binary_search(arr4, target4)
    print(f"Ціль менша за всі елементи:")
    print(f"Масив: {arr4}")
    print(f"Шукаємо: {target4}")
    print(f"Результат: {result4}")
    print(f"Очікуваний upper_bound: 10.0")
    print()
    
    # Порожній масив
    arr5 = []
    target5 = 5.0
    result5 = binary_search(arr5, target5)
    print(f"Порожній масив:")
    print(f"Масив: {arr5}")
    print(f"Шукаємо: {target5}")
    print(f"Результат: {result5}")
    print()
    
    # Великий масив
    arr6 = [i * 0.1 for i in range(1000)]  # [0.0, 0.1, 0.2, ..., 99.9]
    target6 = 42.42
    result6 = binary_search(arr6, target6)
    print(f"Великий масив:")
    print(f"Довжина масиву: {len(arr6)}")
    print(f"Шукаємо: {target6}")
    print(f"Результат: {result6}")
    print(f"Очікуваний upper_bound: 42.4 або 42.5")
    print()
    
    # Дроби з високою точністю
    arr7 = [0.123456789, 0.234567891, 0.345678912, 0.456789123]
    target7 = 0.3
    result7 = binary_search(arr7, target7)
    print(f"Дроби з високою точністю:")
    print(f"Масив: {arr7}")
    print(f"Шукаємо: {target7}")
    print(f"Результат: {result7}")
    print(f"Очікуваний upper_bound: 0.345678912")


# Альтернативна версія з більш простим підходом
def binary_search_simple(arr, target):
    # Спрощена версія двійкового пошуку з верхньою межею.
    
    if not arr:
        return (0, None)
    
    left, right = 0, len(arr) - 1
    iterations = 0
    upper_bound = None
    
    while left <= right:
        iterations += 1
        mid = (left + right) // 2
        
        if arr[mid] < target:
            left = mid + 1
        else:
            # arr[mid] >= target
            upper_bound = arr[mid]
            right = mid - 1
    
    return (iterations, upper_bound)


if __name__ == "__main__":
    # Запуск тестів
    test_binary_search()
    
    # Додатковий приклад використання
    print("\n" + "="*50)
    print("Додатковий приклад використання:")
    
    numbers = [1.5, 3.2, 4.8, 7.1, 9.6, 12.3]
    
    search_values = [3.2, 5.0, 0.0, 15.0]
    
    for value in search_values:
        iterations, upper = binary_search(numbers, value)
        if upper is not None:
            print(f"Для значення {value}: {iterations} ітерацій, верхня межа = {upper}")
        else:
            print(f"Для значення {value}: {iterations} ітерацій, верхньої межі немає")