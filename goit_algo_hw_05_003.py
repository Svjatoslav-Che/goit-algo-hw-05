import timeit
import math

# Алгоритм Боєра-Мура
def boyer_moore_search(text, pattern):
    m, n = len(pattern), len(text)
    if m == 0:
        return 0
    # Створюємо таблицю останніх входжень символів у підрядок
    last_occurrence = {}
    for i in range(m):
        last_occurrence[pattern[i]] = i
    # Починаємо порівняння з кінця підрядка
    i = m - 1  # індекс в тексті
    j = m - 1  # індекс в підрядку
    while i < n:
        if text[i] == pattern[j]:
            if j == 0:
                return i  # знайдено повне співпадіння
            i -= 1
            j -= 1
        else:
            # Обчислюємо зсув за таблицею останніх входжень
            last = last_occurrence.get(text[i], -1)
            i += m - min(j, last + 1)
            j = m - 1
    return -1

# Алгоритм Кнута-Морріса-Пратта
def kmp_search(text, pattern):
    def compute_lps(pattern):
        # Обчислюємо префікс-функцію (LPS - longest proper prefix which is also suffix)
        lps = [0] * len(pattern)
        length = 0
        i = 1
        while i < len(pattern):
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        return lps

    if not pattern:
        return 0
    lps = compute_lps(pattern)
    i = j = 0
    while i < len(text):
        if pattern[j] == text[i]:
            i += 1
            j += 1
            if j == len(pattern):
                return i - j  # знайдено
        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1

# Алгоритм Рабіна-Карпа
def rabin_karp_search(text, pattern, d=256, q=101):
    m, n = len(pattern), len(text)
    if m > n:
        return -1
    h = pow(d, m - 1) % q
    p_hash = t_hash = 0
    # Обчислюємо хеш для підрядка та першого вікна тексту
    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % q
        t_hash = (d * t_hash + ord(text[i])) % q
    # Пересуваємо вікно по тексту
    for i in range(n - m + 1):
        if p_hash == t_hash and text[i:i+m] == pattern:
            return i
        if i < n - m:
            # Обчислюємо хеш для наступного вікна
            t_hash = (d * (t_hash - ord(text[i]) * h) + ord(text[i+m])) % q
            t_hash = (t_hash + q) % q  # уникаємо від'ємних значень
    return -1

# Завантаження тексту з файлу
def load_text(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Файл {filename} не знайдено. Перевірте, що файл знаходиться в тій самій папці.")
        return ""
    except UnicodeDecodeError:
        try:
            with open(filename, 'r', encoding='cp1251') as file:
                return file.read()
        except:
            print(f"Не вдалося прочитати файл {filename} з кодуванням utf-8 чи cp1251.")
            return ""

# Вимірювання часу виконання
def benchmark_algorithms(text, pattern, algorithm_func):
    timer = timeit.Timer(lambda: algorithm_func(text, pattern))
    # Виконуємо 100 запусків та обчислюємо середній час
    execution_time = timer.timeit(number=100) / 100
    return execution_time

def main():
    # Назви файлів
    files = ['stat1.txt', 'stat2.txt']
    
    # Підрядки для пошуку
    existing_pattern = "алгоритм"
    non_existing_pattern = "xyzoptimization"
    
    # Список алгоритмів для тестування
    algorithms = [
        ("Боєра-Мура", boyer_moore_search),
        ("Кнута-Морріса-Пратта", kmp_search),
        ("Рабіна-Карпа", rabin_karp_search)
    ]
    
    print("=" * 70)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ ПОШУКУ ПІДРЯДКА")
    print("=" * 70)
    
    # Тестування для кожного файлу
    for filename in files:
        print(f"\nФайл: {filename}")
        print("-" * 70)
        
        # Завантажуємо текст
        text = load_text(filename)
        if not text:
            print("Пропускаємо цей файл.")
            continue
        
        print(f"Розмір тексту: {len(text)} символів\n")
        
        # Тестуємо для обох підрядків
        for pattern_type, pattern in [("Існуючий", existing_pattern),
                                     ("Неіснуючий", non_existing_pattern)]:
            print(f"  Пошук підрядка '{pattern}' ({pattern_type}):")
            
            # Тестуємо кожен алгоритм
            results = []
            for name, func in algorithms:
                time_taken = benchmark_algorithms(text, pattern, func)
                results.append((name, time_taken))
            
            # Сортуємо результати за швидкістю
            results.sort(key=lambda x: x[1])
            
            # Виводимо результати
            for i, (name, time_taken) in enumerate(results):
                if i == 0:
                    print(f"    🥇 {name:30} {time_taken:.8f} сек.")
                elif i == 1:
                    print(f"    🥈 {name:30} {time_taken:.8f} сек.")
                else:
                    print(f"    🥉 {name:30} {time_taken:.8f} сек.")
            print()
    
    print("=" * 70)
    print("ВИСНОВКИ:")
    print("=" * 70)
    print("1. Алгоритм Боєра-Мура зазвичай найшвидший для текстів з великим алфавітом.")
    print("2. Алгоритм Кнута-Морріса-Пратта стабільний для будь-яких текстів.")
    print("3. Алгоритм Рабіна-Карпа ефективний для пошуку кількох підрядків одночасно.")
    print("4. Швидкість залежить від розміру тексту, підрядка та алфавіту.")

if __name__ == "__main__":
    main()