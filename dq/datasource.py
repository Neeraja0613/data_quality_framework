import pandas as pd

class DataSource:
    @staticmethod
    def load(source_config):
        source_type = source_config["type"]

        if source_type == "csv":
            return pd.read_csv(source_config["path"])

        elif source_type == "dataframe":
            return source_config["data"]

        else:
            raise ValueError("Unsupported data source")