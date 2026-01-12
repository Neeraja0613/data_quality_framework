from .base import BaseExpectation

class ExpectColumnToNotBeNull(BaseExpectation):
    def validate(self, df):
        col = self.config["column"]
        nulls = df[col].isnull().sum()
        return self.result(nulls == 0, {"null_count": int(nulls)})


class ExpectColumnValuesToBeUnique(BaseExpectation):
    def validate(self, df):
        col = self.config["column"]
        duplicates = df[col].duplicated().sum()
        return self.result(duplicates == 0, {"duplicate_count": int(duplicates)})


class ExpectColumnValuesToBeOfType(BaseExpectation):
    def validate(self, df):
        col = self.config["column"]
        dtype = self.config["dtype"]
        actual = df[col].dtype.name
        return self.result(dtype in actual, {"actual_dtype": actual})


class ExpectColumnValuesToBeInSet(BaseExpectation):
    def validate(self, df):
        col = self.config["column"]
        allowed = set(self.config["allowed_values"])
        invalid = (~df[col].isin(allowed)).sum()
        return self.result(invalid == 0, {"invalid_count": int(invalid)})


class ExpectColumnValuesToBeBetween(BaseExpectation):
    def validate(self, df):
        col = self.config["column"]
        min_v = self.config["min_value"]
        max_v = self.config["max_value"]
        invalid = ((df[col] < min_v) | (df[col] > max_v)).sum()
        return self.result(invalid == 0, {"invalid_count": int(invalid)})


class ExpectColumnMeanToBeBetween(BaseExpectation):
    def validate(self, df):
        col = self.config["column"]
        mean = df[col].mean()
        success = self.config["min_value"] <= mean <= self.config["max_value"]
        return self.result(success, {"mean": float(mean)})
