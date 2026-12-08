class ValidationEngine():

    def __init__(self, validators):
        self.validators = validators
    
    def validate(self, df):

        for validator in self.validators:
            df = validator.validate(df) 

        return df