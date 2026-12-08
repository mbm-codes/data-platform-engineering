class NullValidator(Validator):

    def validate(self, df: DataFrame, col_nm) -> DataFrame:
        return df.filter(F.col(col_nm).isNotNull())

