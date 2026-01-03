import requests
import allure


class KinopoiskAPI:
    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url
        self.api_key = api_key
        self.headers = {
            'X-API-KEY': api_key,
            'Content-Type': 'application/json'
        }

    @allure.step("Поиск фильмов по ключевому слову: {keyword}")
    def search_by_keyword(self, keyword: str):
        url = f"{self.base_url}/api/v2.1/films/search-by-keyword"
        params = {'keyword': keyword}
        response = requests.get(url, headers=self.headers,
                                params=params)
        return response

    @allure.step("Получение информации о фильме по ID: {film_id}")
    def get_film_by_id(self, film_id: int):
        url = f"{self.base_url}/api/v2.2/films/{film_id}"
        response = requests.get(url, headers=self.headers)
        return response

    @allure.step("Получение топ фильмов")
    def get_top_films(self, top_type: str = "TOP_100_POPULAR_FILMS",
                      page: int = 1):
        url = f"{self.base_url}/api/v2.2/films/top"
        params = {'type': top_type, 'page': page}
        response = requests.get(url, headers=self.headers,
                                params=params)
        return response
