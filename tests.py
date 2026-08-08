import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_rating()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    # тест добавления книги с валидным названием (граничные значения - 1, 39 и 40 символов)
    @pytest.mark.parametrize('name', ['Ы', 'Тридцать девять символов - это не шутка', 'Сорок символов - это уже совсем не шутка'])
    def test_add_new_book_valid_name(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name in collector.get_books_genre()

    # тест добавление книги с невалидным названием (граничные значения - нет символов и 41 символ)
    @pytest.mark.parametrize('name', ['', 'Название ровно из сорока одного символа!!'])
    def test_add_new_book_invalid_name(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name not in collector.get_books_genre()

    # тест на проверку невозможности добавления дубликата книги
    def test_add_new_book_duplicate(Self):
        collector = BooksCollector()
        collector.add_new_book('Башня ласточки')
        collector.set_book_genre('Башня ласточки', 'Фантастика')
        collector.add_new_book('Башня ласточки')
        assert len(collector.get_books_genre()) == 1

    # тест на установку жанра книги
    def test_set_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book('12 стульев')
        collector.set_book_genre('12 стульев', 'Комедии')
        assert collector.get_book_genre('12 стульев') == 'Комедии'

    # тест на проверку невозможности установления жанра, отсутствующего в списке жанров
    def test_set_book_invalid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Гамлет')
        collector.set_book_genre('Гамлет', 'Трагедии')
        assert collector.get_books_genre('Гамлет') == ''

    

