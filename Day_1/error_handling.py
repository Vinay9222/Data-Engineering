# try/expect/finally

# without error handling
# file = open("sales_data.csv")

# with error handling
# try:
#     file = open("sales_data.csv")
#     print(f"File opened successfully")
# except FileNotFoundError:
#     print(f"ERROR: File not found. Check the file path.")
# except PermissionError:
#     print(f"ERROR: No Permission to open this file.")
# except Exception as e:
#     print(f"UNEXPECTED ERROR: {e}")
# finally:
#     print(f"This runs always - use for cleanup")

# try with open and close
# try:
#     with open("sales_data.csv") as file:
#         print(f"File opened successfully")
# except FileNotFoundError:
#     print(f"ERROR: File not found. Check the file path.")
# except PermissionError:
#     print(f"ERROR: No permission to open the file.")
# except Exception as e:
#     print(f"UNEXPECTED ERROR: {e}")


# Common Exceptions 
# ValueError - when a function receives an argument of the right type but an inappropriate value
# try:
#     revenue = float(input("Enter the revenue: "))
# except ValueError:
#     print("ERROR: Invalid input. Please enter a number.")

# keyError - when trying to access a key that does not exist in a dictionary
# config = {"source": "database", format: "csv"}
# try:
#     env = config["env"]
# except KeyError as e:
#     print(f"ERROR: Missing configuration key: {e}")
#     e = "development"

# ZeroDivisionError - when trying to divide by zero

# try:
#     result = 10 / 0
# except ZeroDivisionError:
#     print("ERROR: Cannot divide by zero.")
#     result = 0

# Raise your own exceptions
# def validate_batch_size(bath_size):
#     if bath_size <= 0:
#         raise ValueError(f"Batch size must be a positive integer, Got: {bath_size}")
#     if bath_size > 10000:
#         raise ValueError(f"Batch size is too large max 10000, Got: {bath_size}")
#     return True

# try:
#     validate_batch_size(6000007)
# except ValueError as e:
#     print(f"Validation failed: {e}")

# Logging

import logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s",datefmt="%Y-%m-%d %H:%M:%S")

logger = logging.getLogger(__name__)

logger.info("Pipeline started")
logger.info("Loading data from source")
logger.warning("Data source is slow, consider optimizing")
logger.error("Failed to load data from source")
