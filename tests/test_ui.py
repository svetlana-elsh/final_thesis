import allure
import pytest
import time
from pages.main_page import MainPage


@pytest.mark.ui
class TestKinopoiskUI:

    @allure.feature("UI тесты")
    @allure.story("Поиск фильмов на Кинопоиске")
    @allure.title("Поиск по точному названию фильма")
    def test_search_exact_title(self, browser, config):
        with allure.step("Открыть главную страницу"):
            page = MainPage(browser, config.ui_base_url)
            page.open()

        query = config.get_search_query('exact_title')
        with allure.step(f"Искать фильм '{query}'"):
            page.search_film(query)

        with allure.step("Проверить, что фильм найден"):
            results = page.get_search_results()
            expected = config.get_search_query('exact_title')
            msg = f"Фильм '{expected}' не найден первым"
            assert expected in results[0], msg

    @allure.title("Поиск по части названия фильма")
    def test_search_partial_title(self, browser, config):
        page = MainPage(browser, config.ui_base_url)
        page.open()

        query = config.get_search_query('partial_title')
        page.search_film(query)

        results = page.get_search_results()
        found = any("Назад в будущее" in result
                    for result in results)
        msg = "Фильм 'Назад в будущее' не найден в результатах"
        assert found, msg

    @allure.title("Поиск с опечаткой в названии")
    def test_search_with_typo(self, browser, config):
        page = MainPage(browser, config.ui_base_url)
        page.open()

        query = config.get_search_query('typo_title')
        page.search_film(query)

        results = page.get_search_results()
        msg = "При поиске с опечаткой не получены результаты"
        assert len(results) > 0, msg

    @allure.title("Поиск сериала")
    def test_search_series(self, browser, config):
        page = MainPage(browser, config.ui_base_url)
        page.open()

        query = config.get_search_query('series_title')
        page.search_film(query)

        results = page.get_search_results()
        found = any("Маша и Медведь" in result
                    for result in results)
        msg = "Сериал 'Маша и Медведь' не найден"
        assert found, msg

    @allure.title("Поиск несуществующего фильма")
    def test_search_non_existent(self, browser, config):
        page = MainPage(browser, config.ui_base_url)
        page.open()

        query = config.get_search_query('non_existent')
        page.search_film(query)

        time.sleep(5)

        error_message = page.get_error_message(timeout=10)

        assert "ничего не найдено" in error_message.lower(), \
            f"Не найдено сообщение об ошибке: '{error_message}'"
