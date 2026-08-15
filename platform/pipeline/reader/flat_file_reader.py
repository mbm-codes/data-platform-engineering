
class FlatFileReader(Reader):
    
    def read(self, spark, config):
        return spark.read.csv(config.path, header = config.include_header, inferSchema = config.inferSchema)


