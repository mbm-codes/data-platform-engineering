from abc import abstractmethod, ABC

class Reader(ABC):
    
    @abstractmethod
    def read(self, spark, config):
        pass