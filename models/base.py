from abc import ABC, abstractmethod

class BasePipelineClass(ABC):

    def __init__(self, name, status='IDLE'):
        self.name = name
        self.status = status

    @abstractmethod
    def fetch(self):
        pass

    @abstractmethod
    def transform(self):
        pass

    @abstractmethod
    def load(self):
        pass

    def run(self):
        self.status = 'RUNNING'
        print(f"Pipeline {self.name} status set to {self.status}")
        try:
            self.fetch()
            self.transform()
            self.load()
            self.status = 'SUCCESS'
            print(f"Pipeline {self.name} status set to {self.status}")
        except Exception as e:
            self.status = 'FAILED'
            print(f"Pipeline {self.name} status set to {self.status}")
            raise e
        
        return

    def __str__(self):
        return f"Pipeline {self.name} in Status {self.status}"
    
    def __repr__(self):
        return f"Pipeline(name: {self.name}, status: {self.status})"

