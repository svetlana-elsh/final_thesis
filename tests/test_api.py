import allure
import pytest


@pytest.mark.api
class TestKinopoiskAPI:

    @allure.feature("API тесты")
    @allure.story("Тестирование API Кинопоиска")
    @allure.title("Поиск фильма по названию на кириллице")
    def test_search_cyrillic(self, api_client, config):
        query = config.get_search_query('cyrillic')
        response = api_client.search_by_keyword(query)

        msg = f"Ожидался статус 200, получен {response.status_code}"
        assert response.status_code == 200, msg

        data = response.json()
        assert 'films' in data, "В ответе отсутствует ключ 'films'"
        assert len(data['films']) > 0, "Не найдено фильмов"

        film_titles = [film.get('nameRu', '')
                       for film in data['films']]
        found = any("гамбит" in title.lower()
                    for title in film_titles)
        msg = "Фильм 'Турецкий гамбит' не найден в результатах"
        assert found, msg

    @allure.title("Поиск фильма по названию на латинице")
    def test_search_latin(self, api_client, config):
        query = config.get_search_query('latin')
        response = api_client.search_by_keyword(query)

        assert response.status_code == 200
        data = response.json()
        assert len(data['films']) > 0

        film_titles = [film.get('nameEn', '')
                       for film in data['films']]
        found = any("gambit" in title.lower()
                    for title in film_titles)
        msg = "Фильм 'Turkish Gambit' не найден в результатах"
        assert found, msg

    @allure.title("Поиск фильма по названию с цифрами")
    def test_search_with_numbers(self, api_client, config):
        query = config.get_search_query('with_numbers')
        response = api_client.search_by_keyword(query)

        assert response.status_code == 200
        data = response.json()

        found = False
        for film in data['films']:
            name_ru = film.get('nameRu', '').lower()
            name_en = film.get('nameEn', '').lower()
            if '2012' in name_ru or '2012' in name_en:
                found = True
                break

        msg = "Не найдено фильмов с '2012' в названии"
        assert found, msg

    @allure.title("Запрос с невалидным API токеном")
    def test_invalid_api_token(self, api_client_invalid, config):
        response = api_client_invalid.search_by_keyword("тест")

        msg = (f"Ожидался статус 401 для невалидного токена, "
               f"получен {response.status_code}")
        assert response.status_code == 401, msg

        data = response.json()
        assert 'message' in data, "Нет сообщения об ошибке"
        message = data['message'].lower()
        has_permissions = 'permissions' in message
        has_unauthorized = 'unauthorized' in message
        msg = "Неверное сообщение об ошибке"
        assert has_permissions or has_unauthorized, msg

    @allure.title("Поиск с пустым запросом")
    def test_empty_search_query(self, api_client):
        response = api_client.search_by_keyword("")

        if response.status_code == 200:
            data = response.json()
            assert 'films' in data
        elif response.status_code == 400:
            data = response.json()
            assert 'message' in data
        else:
            msg = f"Неожиданный статус код: {response.status_code}"
            pytest.fail(msg)
