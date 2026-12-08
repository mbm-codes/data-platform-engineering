class Validator(ABC):
    
    @abstractmethod
    def validate(self, df: DataFrame) -> DataFrame:
        pass