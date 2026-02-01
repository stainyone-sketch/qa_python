1. def test_add_new_book_valid_title_less_than_40_symbols_pass(self, collector):
Книга с названием из <40 символов добавляется корректно 

2. def test_add_new_book_valid_title_40_symbols_pass(self, collector):
Книга с названием из 40 символов добавляется корректно

3. def test_add_new_book_valid_title_39_symbols_pass(self, collector):
Книга с названием из 39 символов добавляется корректно

4. def test_add_new_book_title_more_than_40_symbols_fail(self, collector):
Книга с названием >40 символов не добавляется

5. def test_add_new_book_empty_title_fail(self, collector):
Книга с пустым название не добавляется

6. def test_add_new_book_duplicate_fail(self, collector):
Повторное добавление книги не допускается

7. def test_set_book_genre_valid_pass(self, collector, book_title, genre):
Установка корректного жанра для книги

8. def test_set_book_genre_invalid_fail(self, collector):
Установка жанра для несуществующей книги не допускается

9. def test_set_book_genre_nonexistent_genre_fail(self, collector):
Установка несуществующего жанра не допускается

10. def test_get_book_genre_existing_book_pass(self, collector):
Предварительно добавленная в коллекцию книга возвращает значение жанра (или пустую строку по умолчанию)

11. def test_get_book_genre_nonexistent_book_fail(self, collector):
Если книга не добавлена в коллекцию, метод возвращает None, означающий отсутствие книги

12. def test_get_books_genre_returns_current_dict_pass(self, collector):
метод get_books_genre() возвращает актуальный словарь books_genre.
    Сценарии:
    - Пустой словарь
    - Словарь с одной книгой
    - Словарь с несколькими книгами (разные жанры)

13. def test_get_books_with_specific_genre_pass(self, collector, genre, expected_books):
Получение книг по жанру успешно

14. def test_get_books_for_children_pass(self, collector):
Получение книг для детей

15. def test_add_book_in_favorites_existing_book_pass(self, collector):
Добавление книги в избранное успешно (книга существует)

16. def test_add_book_in_favorites_duplicate_fail(self, collector):
Повторное добавление в избранное не допускается

17. def test_delete_book_from_favorites_pass(self, collector):
Удаление книги из избранного успешно
  
18. def test_get_list_of_favorites_books_empty_pass(self, collector):
Если ни одна книга не была добавлена в избранное, то возвращается пустой список