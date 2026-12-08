class AgeValidator(Validator):

    def validate(self, df: DataFrame, col_nm, age_val) -> DataFrame:
        return df.filter(F.col(col_nm) >= age_val)