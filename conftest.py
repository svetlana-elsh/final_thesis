import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import allure
import time
from config.config import Config


@pytest.fixture
def config():
    return Config()


@pytest.fixture
def browser():
    with allure.step("Открыть и настроить браузер"):
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        driver.implicitly_wait(10)
        driver.maximize_window()

        # ПАУЗА ДЛЯ КАПЧИ
        time.sleep(30)

        yield driver

    with allure.step("Закрыть браузер"):
        driver.quit()


@pytest.fixture
def api_client(config):
    from api.kinopoisk_api import KinopoiskAPI
    return KinopoiskAPI(config.api_base_url, config.api_key)


@pytest.fixture
def api_client_invalid(config):
    from api.kinopoisk_api import KinopoiskAPI
    return KinopoiskAPI(config.api_base_url,
                        config.invalid_api_key)
