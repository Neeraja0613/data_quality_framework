from .base import BaseExpectation

class ExpectTableRowCountToBeBetween(BaseExpectation):
    def validate(self, df):
        rows = len(df)
        success = self.config["min_rows"] <= rows <= self.config["max_rows"]
        return self.result(success, {"row_count": rows})
