# function Basic return

def calculate_load_time(row_count, rows_per_second=50000):
    """
    Estimates pipline load time based on row count and processing speed.
    
    Args:
        row_count (int): The number of rows to process.
        rows_per_second (int): The processing speed in rows per second. Default is 50000.
        
    Returns:
        float: Estimated load time in seconds.
    """
    time_seconds = row_count / rows_per_second
    return round(time_seconds, 2)


# multiple return values
def analyze_dataset(records):
    """
    Analyzes a list of records for quality.
    Args : 
        records (list): List of dictionaries
        
    Returns:
        tuple: (valid_count, invalid_count, quality_score)
        
    """
    valid = 0 
    invalid = 0
    
    for record in records:
        if record.get("id") and record.get("amount") is not None:
            valid += 1
        else :
            invalid += 1
        
    total = valid + invalid
    quality_score = round((valid/total)*100,2) if total > 0 else 0

    return valid, invalid, quality_score

# *args

def build_pipeline(*stages):
    """
        Build a pipeline from given stages in order.
    """

    print("\nPipeline Architecture: ")
    print("-"*30)
    for i, stages in enumerate(stages, 1):
        arrow = "->" if i < len(stages) else ""
        print(f"    Stage {i}:  {stages}{arrow}")
    print("-"*30)

# **kwargs

def create_connection(**params):
    """ Creates a database connection config from keyword args."""
    print("\nConnection Configuration: ")
    requried_keys = ["host", "database", "username"]
    for key in requried_keys:
        if key not in params:
            raise KeyError(f"Missing required parameter: {key}")
    for key, value in params.items():
        print(f"    {key} : {value}")
    return params


#   RUN ALL FUNCTIONS

# Function 1 
rows = 2500000000
time_est = calculate_load_time(rows)
print(f"Estimated load time for {rows:,} rows:{time_est} seconds")

# Function 2
sample_data = [
    {"id": 1, "amount": 100},
    {"id": 2, "amount": 200},
    {"id": None, "amount": 150},
    {"id": 4, "amount": None},
    {"id": 5, "amount": 300}
]

valid, invalid, quality = analyze_dataset(sample_data)
print(f"\nDataset Analysis: Valid Records: {valid}, Invalid Records: {invalid}.\n Quality Score: {quality}%")


# Function 3
build_pipeline("Extract", "Validate", "Transform", " Enrich", "Load")

# Function 4
try :
    conn = create_connection(
        host="azure-sql-server.database.windows.net",
        database="sales_dwh",
        username="pipeline_user",
        passwords="vinay123",
        port=1433
    )

except:
    