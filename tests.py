import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:


    # тест добавления книги с валидным названием (граничные значения - 1, 39 и 40 символов) (№1)
    @pytest.mark.parametrize('name', ['Ы', 'Тридцать девять символов - это не шутка', 'Сорок символов - это уже совсем не шутка'])
    def test_add_new_book_valid_name(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name in collector.get_books_genre()

    # тест невозможности добавления книги с невалидным названием (граничные значения - нет символов и 41 символ) (№2)
    @pytest.mark.parametrize('name', ['', 'Название ровно из сорока одного символа!!'])
    def test_add_new_book_invalid_name(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name not in collector.get_books_genre()

    # тест невозможности добавления дубликата книги (№3)
    def test_add_new_book_duplicate(Self):
        collector = BooksCollector()
        collector.add_new_book('Башня ласточки')
        collector.set_book_genre('Башня ласточки', 'Фантастика')
        collector.add_new_book('Башня ласточки')
        assert len(collector.get_books_genre()) == 1

    # тест установки жанра книги (№4)
    def test_set_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book('12 стульев')
        collector.set_book_genre('12 стульев', 'Комедии')
        assert collector.get_book_genre('12 стульев') == 'Комедии'

    # тест невозможности установления жанра, отсутствующего в списке жанров (№5)
    def test_set_book_invalid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Гамлет')
        collector.set_book_genre('Гамлет', 'Трагедии')
        assert collector.get_book_genre('Гамлет') == ''

    # тест вывода жанра книги по её названию (№6)
    def test_get_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Башня ласточки')
        collector.set_book_genre('Башня ласточки', 'Фантастика')
        assert collector.get_book_genre('Башня ласточки') == 'Фантастика'

    # тест вывода списка книг с определённым жанром (№7)
    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book('12 стульев')
        collector.set_book_genre('12 стульев', 'Комедии')
        collector.add_new_book('Золотой телёнок')
        collector.set_book_genre('Золотой телёнок', 'Комедии')
        collector.add_new_book('Башня ласточки')
        collector.set_book_genre('Башня ласточки', 'Фантастика')
        books_list=collector.get_books_with_specific_genre('Комедии')
        assert sorted(books_list) == ['12 стульев', 'Золотой телёнок']

    # тест вывода текущего словаря books_genre (№8)
    def test_get_books_genre(self):
        collector = BooksCollector()
        collector.add_new_book('12 стульев')
        collector.set_book_genre('12 стульев', 'Комедии')
        collector.add_new_book('Башня ласточки')
        collector.set_book_genre('Башня ласточки', 'Фантастика')
        assert collector.get_books_genre() == {'12 стульев': 'Комедии', 'Башня ласточки': 'Фантастика'}

    # тест вывода книг, подходящих детям (№9)
    def test_get_books_for_children(self):
        collector = BooksCollector()
        collector.add_new_book('12 стульев')
        collector.set_book_genre('12 стульев', 'Комедии')
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        assert collector.get_books_for_children() == ['12 стульев']

    # тест добавления книги в "Избранное" (№10)
    def test_add_book_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('12 стульев')
        collector.set_book_genre('12 стульев', 'Комедии')
        collector.add_book_in_favorites('12 стульев')
        assert '12 стульев' in collector.get_list_of_favorites_books()

    # тест невозможности повторного добавления книги в "Избранное" (№11)
    def test_add_book_in_favorites_dubl(self):
        collector = BooksCollector()
        collector.add_new_book('12 стульев')
        collector.set_book_genre('12 стульев', 'Комедии')
        collector.add_book_in_favorites('12 стульев')
        collector.add_book_in_favorites('12 стульев')
        assert len(collector.get_list_of_favorites_books()) == 1

    # тест удаления книги из "Избронного" (№12)
    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        collector.add_book_in_favorites('Оно')
        collector.delete_book_from_favorites('Оно')
        assert len(collector.get_list_of_favorites_books()) == 0
