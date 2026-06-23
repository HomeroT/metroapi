import os
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo

class FeedConfig:
    def __init__(self, url: str, fetched_at: datetime, interval: int=30, expiry: int=12):
        self._url = url
        self._fetched_at = fetched_at
        self.interval = interval
        self.expiry = expiry

    def __repr__(self):
        return f"FeedConfig(url={self._url},fetched_at={self._fetched_at},interval={self.interval},expiry={self.expiry})"
    
    def __str__(self):
        return f"Authed url ({self._url}) fetched at {self._fetched_at}. Expires every {self.expiry} hours, refreshing data every {self.interval} seconds"
    
    @property
    def expires_in(self):
        dt_mexico = ZoneInfo("America/Mexico_City")
        expiry_time = self._fetched_at + timedelta(hours=self.expiry) - datetime.now(dt_mexico)
        return str(expiry_time) if expiry_time > timedelta(0) else "EXPIRED"
    
    @property
    def is_expired(self):
        return self.expires_in == 'EXPIRED'

        

class AppConfig:
    def __init__(self, db, feedConfig: FeedConfig):
        self.feedConfig = feedConfig
        self.db = db

    def __repr__(self):
        return f"AppConfig(db={self.db},feedConfig={repr(self.feedConfig)})"
    
    def __str__(self):
        return f"""AppConfiguration: 
        db hosted in: {self.db}
        feedConfig: {str(self.feedConfig)}
        """
    

def main():
    dt_mexico = ZoneInfo("America/Mexico_City")
    feedConfig = FeedConfig('Fakeurl',datetime.now(dt_mexico))
    print(feedConfig)
    print(feedConfig.expires_in)
    print(feedConfig.is_expired)

    appConfig = AppConfig('mydb', feedConfig)
    print(appConfig)
    
if __name__ == "__main__":
    main()
    