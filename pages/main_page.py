from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
import time


class MainPage:
    def __init__(self, driver: WebDriver, base_url: str):
        self.driver = driver
        self.base_url = base_url
        self.search_input = (By.CSS_SELECTOR,
                             'input[name="kp_query"]')
        self.search_results = (By.CSS_SELECTOR,
                               ".search_results .name")
        # ОБНОВЛЕННЫЙ СЕЛЕКТОР ДЛЯ СООБЩЕНИЯ ОБ ОШИБКЕ
        self.error_message = (By.CSS_SELECTOR,
                              "h2.textorangebig")

    @allure.step("Открыть главную страницу")
    def open(self):
        self.driver.get(self.base_url)
        # ПАУЗА ПЕРЕД ПОИСКОМ
        print("\nПауза после открытия страницы (30 сек)...")
        time.sleep(30)

    @allure.step("Выполнить поиск фильма: {film_name}")
    def search_film(self, film_name: str):
        search_element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.search_input)
        )
        search_element.clear()
        search_element.send_keys(film_name)
        search_element.submit()
        # Пауза после поиска
        time.sleep(5)

    @allure.step("Получить результаты поиска")
    def get_search_results(self, timeout: int = 10):
        try:
            results = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_all_elements_located(
                    self.search_results)
            )
            return [result.text for result in results]
        except Exception:
            return []

    @allure.step("Получить сообщение об ошибке")
    def get_error_message(self, timeout: int = 5):
        try:
            error = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(self.error_message)
            )
            return error.text
        except Exception:
            return "Сообщение об ошибке не найдено"
