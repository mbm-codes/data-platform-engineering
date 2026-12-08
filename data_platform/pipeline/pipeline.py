from abc import ABC, abstractmethod
from pyspark.sql import SparkSession, DataFrame
from pyspark.sql import functions as F

class Pipeline(ABC):

    def __init__(self, spark: SparkSession):
        self.spark = spark

    @abstractmethod
    def read(self) -> DataFrame:
        pass
    
    @abstractmethod
    def validate(self, df: DataFrame) -> DataFrame:
        pass

    @abstractmethod
    def transform(self, df: DataFrame) -> DataFrame:
        pass
    
    @abstractmethod
    def write(self, df: DataFrame) -> None:
        pass

    def run(self) -> None:
        df = self.read()
        df = self.validate(df)
        df = self.transform(df)
        self.write(df)

class CustomerPipeline(Pipeline):

    def __init__(self):
        self.validation_engine = ValidationEngine([
            NullValidator(), 
            DuplicateValidator()]
        )

    def read(self):
        return self.spark.read.csv("path", header=True, inferSchema=True)
    
    def validate(self, df):
        return self.validation_engine.validate()
    
    def transform(self, df):
        return df.filter(F.col("age") > 21)
    
    def write(self, df):
        self.spark.write.mode("overwrite").saveAsTable("tbl")











    
