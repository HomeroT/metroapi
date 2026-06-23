from models.base import BasePipelineClass
from config import AppConfig, FeedConfig
from models.consumer import Consumer
from validators.validator import Vehicle, VehicleValidator, ValidationError
from google.transit import gtfs_realtime_pb2
from dotenv import load_dotenv
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
import os



class Transformer(BasePipelineClass):
    def __init__(self, name, appConfig: AppConfig, consumer:Consumer,  status='IDLE'):
        super().__init__(name, status)
        self.appConfig = appConfig
        self.consumer = consumer
        self._clean_vehicles = []
        self._raw_data = None

    def fetch(self):
        pass
        
    def transform(self):
        self._raw_data = self.consumer.raw_data
        feed = gtfs_realtime_pb2.FeedMessage()
        feed.ParseFromString(self._raw_data)

        vehicle_validator = VehicleValidator()
        dt_mexico = ZoneInfo("America/Mexico_City")
        
        for entity in feed.entity:
           # entity.vehicle.trip: start time, start_date, route_id, direction_id
           # entity.vehicle.position: latitude, longitude, bearing, odometer, speed
           # entity.vehicle.vehicle: id, label, license_plate
            try:
                vehicle = Vehicle(entity.vehicle.position.speed,(entity.vehicle.position.latitude, entity.vehicle.position.longitude),int(entity.vehicle.vehicle.id),entity.vehicle.vehicle.license_plate,timestamp=datetime.fromtimestamp(entity.vehicle.timestamp,dt_mexico))
                vehicle_validator.validate(vehicle)
                self._clean_vehicles.append(vehicle)
            except (ValueError,ValidationError) as e:
                print(f'input error while creating vehicle with id {entity.vehicle.vehicle.id} error: {e}')
                print(entity.vehicle.position.speed,(entity.vehicle.position.latitude, entity.vehicle.position.longitude),entity.vehicle.vehicle.id,datetime.fromtimestamp(entity.vehicle.timestamp,dt_mexico))
            
        print('\n',f'{len(self._clean_vehicles)} records loaded')

    def load(self):
        pass


def main():  
    load_dotenv(dotenv_path='config.env')

    api_url = os.getenv('API_URL')

    feedConfig = FeedConfig(api_url,datetime.now(timezone.utc))
    consume_pipeline = Consumer('Consumer', appConfig=AppConfig('db',feedConfig))

    consume_pipeline.run()
    transformer_pipeline = Transformer('Transformer', appConfig=AppConfig('db',feedConfig),consumer=consume_pipeline)

    transformer_pipeline.run()



if __name__ == "__main__":
    main()