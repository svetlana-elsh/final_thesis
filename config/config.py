import configparser
import json
import os
from dotenv import load_dotenv


class Config:
    def __init__(self):
        # Загружаем переменные из .env
        load_dotenv()

        self.config = configparser.ConfigParser()
        self.config.read('config/settings.ini')

        with open('config/test_data.json', 'r',
                  encoding='utf-8') as f:
            self.test_data = json.load(f)

    @property
    def ui_base_url(self):
        return self.config.get('ui', 'base_url')

    @property
    def api_base_url(self):
        return self.config.get('api', 'base_url')

    @property
    def api_key(self):
        # ТОЛЬКО из .env
        return os.getenv('API_KEY')

    @property
    def invalid_api_key(self):
        # Из settings.ini
        return self.config.get('api', 'invalid_api_key')

    def get_search_query(self, key):
        return self.test_data['search_queries'][key]
