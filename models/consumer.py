from models.base import BasePipelineClass
from config import AppConfig, FeedConfig
from dotenv import load_dotenv
from datetime import datetime, timezone
import os
import requests
from zoneinfo import ZoneInfo


class Consumer(BasePipelineClass):
    def __init__(self, name, appConfig: AppConfig, status='IDLE'):
        super().__init__(name, status)
        self.appConfig = appConfig
        self._raw_data = None

    def fetch(self):
        if self.appConfig.feedConfig.is_expired:
            raise ValueError("Url already expired")
        
        response = requests.get(self.appConfig.feedConfig._url)
        response.raise_for_status()

        self._raw_data = response.content

    @property
    def raw_data(self):
        return self._raw_data
        
    
    def transform(self):
        pass

    def load(self):
        pass
    
def main():
    load_dotenv(dotenv_path='config.env')

    api_url = os.getenv('API_URL')

    dt_mexico = ZoneInfo("America/Mexico_City")

    feedConfig = FeedConfig(api_url,datetime.now(dt_mexico))
    pipeline = Consumer('Consumer', appConfig=AppConfig('db',feedConfig))

    pipeline.run()

if __name__ == '__main__':
    main()