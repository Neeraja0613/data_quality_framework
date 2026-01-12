# Data Quality Validation Framework
A reusable and extensible **data quality framework** inspired by *Great Expectations*. This project allows users to **define data quality rules declaratively**, validate datasets programmatically, and generate **structured JSON reports** describing data health.

## Project Overview
The reliability of data analytics, machine learning models, and business intelligence dashboards depends entirely on data quality. Poor-quality data can lead to incorrect insights and flawed business decisions.

This framework provides:
* A reusable data quality validation engine
* Declarative data quality rules (data contracts)
* Clear pass/fail validation results
* Actionable, machine-readable JSON reports


## Framework Architecture & Design
The framework is designed using a **modular and extensible architecture**, with a clear separation of concerns.

### 1 Data Source Layer
Responsible for loading data into the framework.
* Supports CSV files
* Supports in-memory Pandas DataFrames
* Handles basic error scenarios (e.g., missing files)

### 2️ Expectation Layer
Defines individual data quality checks.
* Each expectation is implemented as a separate class
* All expectations inherit from a common `BaseExpectation`
* Column-level and table-level expectations are separated into modules
This design makes it easy to add new expectations without modifying existing code.

### 3️ Validation Engine
* Parses the expectation suite defined in YAML
* Dynamically instantiates expectation classes
* Executes each expectation against the dataset
* Collects validation results (pass/fail + observed values)

### 4️ Reporting Layer
* Generates a structured JSON validation report
* Includes metadata (dataset name, timestamp)
* Includes overall success status
* Includes detailed results for each expectation


## Project Structure

```
data_quality_framework/
│
├── dq/                         
│   ├── datasource.py           
│   ├── runner.py               
│   ├── report.py               
│   └── expectations/           
│       ├── base.py             
│       ├── column.py           
│       └── table.py            
│
├── configs/                    
│   └── expectation_suite.yaml
│
├── data/                       
│   └── bad_data.csv
│
├── examples/                   
│   ├── sample_data.csv         
│   ├── expectation_suite.yaml  
│   ├── run_example.py          
│   └── sample_report.json      
│
├── cli.py                      
├── requirements.txt
└── README.md
```


## Setup and Installation
Follow the steps below to set up and run the project locally.

### 1️ Clone the Repository
```bash
git clone <your-repository-url>
cd data_quality_framework
```

### 2️ Create and Activate a Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3️ Install Dependencies
```bash
pip install -r requirements.txt
```

## User Guide
This section explains how to **define an expectation suite** and **run a validation check against a CSV file**.

### Defining an Expectation Suite
Expectation suites are defined declaratively using YAML files.
Example: `examples/expectation_suite.yaml`

```yaml
dataset:
  name: customer_data
  source:
    type: csv
    path: examples/sample_data.csv

expectations:
  - type: expect_column_to_not_be_null
    column: customer_id

  - type: expect_column_values_to_be_unique
    column: customer_id

  - type: expect_column_values_to_be_of_type
    column: age
    dtype: int

  - type: expect_column_values_to_be_in_set
    column: country
    allowed_values: ["India", "USA", "UK"]

  - type: expect_column_values_to_be_between
    column: age
    min_value: 18
    max_value: 60

  - type: expect_column_mean_to_be_between
    column: salary
    min_value: 30000
    max_value: 200000

  - type: expect_table_row_count_to_be_between
    min_rows: 3
    max_rows: 10
```

### Running a Validation Check
Use the provided example script to run the framework on the sample CSV file.

```bash
python examples/run_example.py
```

This script will:
1. Load the sample CSV dataset
2. Execute all configured expectations
3. Generate a validation report
4. Save the report to `examples/sample_report.json`

## Sample Output (JSON Validation Report)
The output is a structured JSON report:

```json
{
  "metadata": {
    "dataset": "customer_data",
    "timestamp": "2026-01-12T05:10:12",
    "overall_success": false
  },
  "results": [
    {
      "expectation_type": "ExpectColumnValuesToBeUnique",
      "success": false,
      "observed_value": {
        "duplicate_count": 1
      }
    }
  ]
}
```

## Supported Expectations
The framework implements the following required expectation types:
1. `expect_column_to_not_be_null`
2. `expect_column_values_to_be_unique`
3. `expect_column_values_to_be_of_type`
4. `expect_column_values_to_be_in_set`
5. `expect_column_values_to_be_between`
6. `expect_column_mean_to_be_between`
7. `expect_table_row_count_to_be_between`

## Extensibility
New expectations can be added easily:
1. Create a new expectation class in `dq/expectations/`
2. Inherit from `BaseExpectation`
3. Implement the `validate()` method
4. Register the expectation in `EXPECTATION_REGISTRY`
The core validation engine does not need to be modified.

## Technologies Used
* Python
* Pandas
* PyYAML

## Author
**Palla Neeraja**