class DuplicateValidator(Validator):

    def validate(self, df: DataFrame, cols) -> DataFrame:
        return df.dropDuplicates(cols)
