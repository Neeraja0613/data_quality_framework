import yaml
from dq.datasource import DataSource
from dq.expectations.column import *
from dq.expectations.table import *
from dq.report import generate_report

EXPECTATION_REGISTRY = {
    "expect_column_to_not_be_null": ExpectColumnToNotBeNull,
    "expect_column_values_to_be_unique": ExpectColumnValuesToBeUnique,
    "expect_column_values_to_be_of_type": ExpectColumnValuesToBeOfType,
    "expect_column_values_to_be_in_set": ExpectColumnValuesToBeInSet,
    "expect_column_values_to_be_between": ExpectColumnValuesToBeBetween,
    "expect_column_mean_to_be_between": ExpectColumnMeanToBeBetween,
    "expect_table_row_count_to_be_between": ExpectTableRowCountToBeBetween,
}

def run_validation(config_path):
    with open(config_path) as f:
        config = yaml.safe_load(f)

    df = DataSource.load(config["dataset"]["source"])

    results = []
    for exp in config["expectations"]:
        exp_type = exp.pop("type")
        expectation = EXPECTATION_REGISTRY[exp_type](exp)
        results.append(expectation.validate(df))

    return generate_report(config["dataset"]["name"], results)
