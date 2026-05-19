#!/usr/bin/env python3
"""
Трекер прочитанных книг
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Any

# ==================== РАБОТА С ФАЙЛАМИ ====================

def load_books() -> List[Dict[str, Any]]:
    """Загрузка книг из JSON файла"""
    if not os.path.exists("books.json"):
        return []
    try:
        with open("books.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_books(books: List[Dict[str, Any]]) -> None:
    """Сохранение книг в JSON файл"""
    with open("books.json", "w", encoding="utf-8") as file:
        json.dump(books, file, ensure_ascii=False, indent=2)

# ==================== ДОБАВЛЕНИЕ КНИГИ ====================

def is_duplicate(books: List[Dict[str, Any]], author: str, title: str) -> bool:
    """Проверка на дубликаты"""
    for book in books:
        if book["author"].lower() == author.lower() and book["title"].lower() == title.lower():
            return True
    return False

def add_book(books: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Добавление новой книги"""
    print("\n" + "=" * 50)
    print("ДОБАВЛЕНИЕ НОВОЙ КНИГИ")
    print("=" * 50)
    
    author = input("Введите автора: ").strip()
    while not author:
        print("❌ Ошибка: Автор не может быть пустым!")
        author = input("Введите автора: ").strip()
    
    title = input("Введите название книги: ").strip()
    while not title:
        print("❌ Ошибка: Название не может быть пустым!")
        title = input("Введите название книги: ").strip()
    
    # Проверка на дубликаты
    if is_duplicate(books, author, title):
        print(f"\n❌ Ошибка: Книга '{title}' уже существует!")
        return books
    
    while True:
        try:
            rating = int(input("Введите оценку (1-5): "))
            if 1 <= rating <= 5:
                break
            print("❌ Оценка должна быть от 1 до 5!")
        except ValueError:
            print("❌ Введите число!")
    
    date_read = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    book = {
        "author": author,
        "title": title,
        "rating": rating,
        "date_read": date_read
    }
    
    books.append(book)
    save_books(books)
    print(f"\n✅ Книга '{title}' добавлена!")
    return books

# ==================== ПРОСМОТР И СТАТИСТИКА ====================

def show_all_books(books: List[Dict[str, Any]]) -> None:
    """Показать все книги"""
    print("\n" + "=" * 70)
    print("СПИСОК ВСЕХ КНИГ")
    print("=" * 70)
    
    if not books:
        print("\n📭 Список книг пуст!\n")
        return
    
    print(f"\n{'№':<4} {'Автор':<25} {'Название':<30} {'Оценка':<10}")
    print("-" * 70)
    
    for idx, book in enumerate(books, 1):
        stars = "★" * book["rating"] + "☆" * (5 - book["rating"])
        print(f"{idx:<4} {book['author'][:24]:<25} {book['title'][:29]:<30} {stars:<10}")
    
    print("-" * 70)
    print(f"\n📊 Всего книг: {len(books)}")

def show_average_rating(books: List[Dict[str, Any]]) -> None:
    """Средняя оценка"""
    print("\n" + "=" * 50)
    print("СРЕДНЯЯ ОЦЕНКА")
    print("=" * 50)
    
    if not books:
        print("\n📭 Нет данных!\n")
        return
    
    total = sum(book["rating"] for book in books)
    average = total / len(books)
    print(f"\n⭐ Средняя оценка: {average:.2f} из 5")
    print(f"📚 Всего книг: {len(books)}")

def show_author_stats(books: List[Dict[str, Any]]) -> None:
    """Статистика по авторам"""
    print("\n" + "=" * 50)
    print("СТАТИСТИКА ПО АВТОРАМ")
    print("=" * 50)
    
    if not books:
        print("\n📭 Нет данных!\n")
        return
    
    author_count = {}
    for book in books:
        author = book["author"]
        author_count[author] = author_count.get(author, 0) + 1
    
    print(f"\n{'Автор':<30} {'Книг':<10}")
    print("-" * 40)
    for author, count in sorted(author_count.items(), key=lambda x: x[1], reverse=True):
        print(f"{author[:29]:<30} {count:<10}")
    print("-" * 40)
    print(f"📚 Всего авторов: {len(author_count)}")

# ==================== УДАЛЕНИЕ КНИГИ ====================

def delete_book(books: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Удаление книги"""
    print("\n" + "=" * 50)
    print("УДАЛЕНИЕ КНИГИ")
    print("=" * 50)
    
    if not books:
        print("\n📭 Список пуст!\n")
        return books
    
    print("\nСписок книг:")
    for idx, book in enumerate(books, 1):
        print(f"{idx}. {book['author']} - {book['title']}")
    
    try:
        choice = int(input(f"\nНомер для удаления (1-{len(books)}) или 0 для отмены: "))
        if choice == 0:
            return books
        if 1 <= choice <= len(books):
            deleted = books.pop(choice - 1)
            save_books(books)
            print(f"\n✅ Книга '{deleted['title']}' удалена!")
        else:
            print(f"\n❌ Введите число от 0 до {len(books)}")
    except ValueError:
        print("\n❌ Введите число!")
    
    return books

# ==================== ГЛАВНОЕ МЕНЮ ====================

def main():
    """Главная функция"""
    books = load_books()
    
    while True:
        print("\n" + "=" * 50)
        print("📚 ТРЕКЕР ПРОЧИТАННЫХ КНИГ")
        print("=" * 50)
        print("\n1. ➕ Добавить книгу")
        print("2. 📖 Показать все книги")
        print("3. ⭐ Средняя оценка")
        print("4. 👨‍💻 Статистика по авторам")
        print("5. 🗑️ Удалить книгу")
        print("6. 🚪 Выход")
        print("-" * 50)
        
        choice = input("\nВыберите действие (1-6): ")
        
        if choice == "1":
            books = add_book(books)
        elif choice == "2":
            show_all_books(books)
        elif choice == "3":
            show_average_rating(books)
        elif choice == "4":
            show_author_stats(books)
        elif choice == "5":
            books = delete_book(books)
        elif choice == "6":
            print("\n👋 До свидания!\n")
            break
        else:
            print("\n❌ Неверный выбор!")
        
        input("\nНажмите Enter...")

if __name__ == "__main__":
    main()
