from main import BooksCollector
import pytest

class TestBooksCollector:

    @pytest.fixture
    def collector(self):
        return BooksCollector()

    def test_add_new_book_valid_title_less_than_40_symbols_pass(self, collector):
        collector.add_new_book("Война и мир")
        assert "Война и мир" in collector.get_books_genre()
        assert collector.get_books_genre()["Война и мир"] == ""

    def test_add_new_book_valid_title_40_symbols_pass(self, collector):
        long_title = "a" * 40
        collector.add_new_book(long_title)
        assert long_title in collector.get_books_genre()
        assert collector.get_books_genre()[long_title] == ""

    def test_add_new_book_valid_title_39_symbols_pass(self, collector):
        long_title = "a" * 39
        collector.add_new_book(long_title)
        assert long_title in collector.get_books_genre()
        assert collector.get_books_genre()[long_title] == ""

    def test_add_new_book_title_more_than_40_symbols_fail(self, collector):
        long_title = "a" * 41
        collector.add_new_book(long_title)
        assert long_title not in collector.get_books_genre()

    def test_add_new_book_empty_title_fail(self, collector):
            collector.add_new_book("")
            assert "" not in collector.get_books_genre()

    def test_add_new_book_duplicate_fail(self, collector):
        collector.add_new_book("Преступление и наказание")
        collector.add_new_book("Преступление и наказание")
        assert len(collector.get_books_genre()) == 1

    @pytest.mark.parametrize("book_title,genre", [
        ("Экспансия", "Фантастика"),
        ("Мобильник", "Ужасы"),
        ("Шерлок Холмс", "Детективы")
    ])
    def test_set_book_genre_valid_pass(self, collector, book_title, genre):
        collector.add_new_book(book_title)
        collector.set_book_genre(book_title, genre)
        assert collector.get_book_genre(book_title) == genre


    def test_set_book_genre_invalid_fail(self, collector):
        collector.set_book_genre("Неизвестная книга", "Фантастика")
        assert collector.get_book_genre("Неизвестная книга") is None


    def test_set_book_genre_nonexistent_genre_fail(self, collector):
        collector.add_new_book("Книга без жанра")
        collector.set_book_genre("Книга без жанра", "Неизвестный жанр")
        assert collector.get_book_genre("Книга без жанра") == ""

    def test_get_book_genre_existing_book_pass(self, collector):
        collector.add_new_book("1984")
        assert collector.get_book_genre("1984") == ""


    def test_get_book_genre_nonexistent_book_fail(self, collector):
        assert collector.get_book_genre("Неизвестная книга") is None

    def test_get_books_genre_returns_current_dict_pass(self, collector):

        assert collector.get_books_genre() == {}

        collector.add_new_book("1984")
        expected_dict = {"1984": ""}
        assert collector.get_books_genre() == expected_dict

        collector.add_new_book("Экспансия")
        collector.set_book_genre("Экспансия", "Фантастика")
        expected_dict["Экспансия"] = "Фантастика"
        assert collector.get_books_genre() == expected_dict

        collector.add_new_book("Оно")
        collector.set_book_genre("Оно", "Ужасы")
        expected_dict["Оно"] = "Ужасы"
        assert collector.get_books_genre() == expected_dict

    @pytest.mark.parametrize("genre,expected_books", [
        ("Фантастика", ["Дюна"]),
        ("Ужасы", ["Кладбище домашних животных"]),
        ("Детективы", ["Убийство в Восточном экспрессе"])
    ])
    def test_get_books_with_specific_genre_pass(self, collector, genre, expected_books):
        for book in expected_books:
            collector.add_new_book(book)
            collector.set_book_genre(book, genre)
        result = collector.get_books_with_specific_genre(genre)
        assert result == expected_books

    def test_get_books_for_children_pass(self, collector):
        collector.add_new_book("Винни-Пух")
        collector.set_book_genre("Винни-Пух", "Мультфильмы")

        collector.add_new_book("Мобильник")
        collector.set_book_genre("Мобильник", "Ужасы")

        collector.add_new_book("Необыкновенные приключения Карика и Вали")
        collector.set_book_genre("Необыкновенные приключения Карика и Вали", "Комедии")

        children_books = collector.get_books_for_children()
        assert "Винни-Пух" in children_books
        assert "Необыкновенные приключения Карика и Вали" in children_books
        assert "Мобильник" not in children_books

    def test_add_book_in_favorites_existing_book_pass(self, collector):
        collector.add_new_book("Властелин колец")
        collector.add_book_in_favorites("Властелин колец")
        assert "Властелин колец" in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_duplicate_fail(self, collector):
        collector.add_new_book("1984")
        collector.add_book_in_favorites("1984")
        collector.add_book_in_favorites("1984")
        assert len(collector.get_list_of_favorites_books()) == 1

    def test_delete_book_from_favorites_pass(self, collector):
        collector.add_new_book("Хоббит или туда и обратно")
        collector.add_book_in_favorites("Хоббит или туда и обратно")
        collector.delete_book_from_favorites("Хоббит или туда и обратно")
        assert "Хоббит или туда и обратно" not in collector.get_list_of_favorites_books()
    
    def test_get_list_of_favorites_books_empty_pass(self, collector):
        assert collector.get_list_of_favorites_books() == []
        