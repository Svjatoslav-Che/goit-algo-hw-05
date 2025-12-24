# Видалено зайву перевірку if self.table[key_hash] is None - таблиця ініціалізується порожніми списками, тому ця перевірка зайва
# Додано метод delete() - для видалення елементів
# Додано метод __contains__() - підтримка оператора in
# Додано параметр default у get() - більш гнучка обробка відсутніх ключів
# Додано __str__() метод - зручне відображення вмісту таблиці
# Додано перехоплення оновлення значення - більш ефективна робота з існуючими ключами

class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(self.size)]
    
    def hash_function(self, key):
        # Хеш-функція з обробкою від'ємних значень
        return hash(key) % self.size
    
    def insert(self, key, value):
        # Вставка або оновлення значення
        key_hash = self.hash_function(key)
        
        # Перевіряємо, чи ключ вже існує
        for i, (k, v) in enumerate(self.table[key_hash]):
            if k == key:
                self.table[key_hash][i] = (key, value)  # Оновлюємо значення
                return
        
        # Якщо ключ не знайдено, додаємо нову пару
        self.table[key_hash].append((key, value))
    
    def get(self, key, default=None):
        # Отримання значення за ключем
        key_hash = self.hash_function(key)
        
        for k, v in self.table[key_hash]:
            if k == key:
                return v
        
        return default  # Повертаємо значення за замовчуванням, якщо ключ не знайдено
    
    def delete(self, key):
        # Видалення ключа з таблиці
        key_hash = self.hash_function(key)
        
        for i, (k, v) in enumerate(self.table[key_hash]):
            if k == key:
                del self.table[key_hash][i]
                return True
        
        return False  # Ключ не знайдено
    
    def __contains__(self, key):
        # Перевірка наявності ключа (оператор 'in')
        key_hash = self.hash_function(key)
        return any(k == key for k, _ in self.table[key_hash])
    
    def __str__(self):
        # Рядкове представлення таблиці
        result = []
        for i, bucket in enumerate(self.table):
            if bucket:
                result.append(f"Bucket {i}: {bucket}")
        return "\n".join(result)


# Тестування
if __name__ == "__main__":
    H = HashTable(5)
    
    # Вставка елементів
    H.insert("apple", 10)
    H.insert("orange", 20)
    H.insert("banana", 30)
    H.insert("apple", 15)  # Оновлення існуючого ключа
    
    # Отримання значень
    print("apple:", H.get("apple"))    # 15
    print("orange:", H.get("orange"))  # 20
    print("grape:", H.get("grape"))    # None
    print("grape:", H.get("grape", "Not found"))  # Not found
    
    # Перевірка наявності ключа
    print("banana in table:", "banana" in H)  # True
    print("grape in table:", "grape" in H)    # False
    
    # Видалення ключа
    print("Delete orange:", H.delete("orange"))
    print("orange after delete:", H.get("orange"))
    
    # Вивід всієї таблиці
    print("\nHash Table Contents:")
    print(H)