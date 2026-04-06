
sap_transactions = [
    {"t_code":"SE16","description":"Data Browser","module":"BASIS"},
    {"t_code":"RSA1","description":"SAP BW","module":"BW"},
    {"t_code":"SE16","description":"Data Browser","module":"BASIS"},
    {"t_code":"LISTCUBE","description":"List Cube Content","module":"BW"},
    {"t_code":"ST05","description":"Performace Trace","module":"BASIS"},
    {"t_code":"RSA1","description":"SAP BW","module":"BW"},
    {"t_code":"RSRT","description":"Query Monitor","module":"BW"},
]

print(f"RAW DATA (Before Processing): ")
print(f"Total records inclusing duplicates :{len(sap_transactions)}")


print(f"="*50)

# Remove Duplicates based on t code

seen = []
unique_transactions = []

for i in sap_transactions:
    if i["t_code"] not in seen:
        seen.append(i["t_code"])
        unique_transactions.append(i["t_code"])

print(f"After deduplication : {len(unique_transactions)} records")

# Filter only BW module transactions
print(f"="*50)

bw_transactions = []

for i in sap_transactions:
    if i["module"] == "BW":
        bw_transactions.append(i)

print(f"="*50)

# Sort by t_code

bw_transactions_sorted = sorted(bw_transactions,key=lambda x:x["t_code"])

print(f"the sorted tcode:\n {'\n' .join(map(str, bw_transactions_sorted)) }")

print(f"="*50)

#output results
print(f"\nPROCESSED DATA (BW Transactions): ")
print(f"="*50)

for i, j in enumerate(bw_transactions_sorted, start=1):
    print(f"{i}. T-code: {j['t_code']}, Description: {j['description']}, Module: {j['module']}")

print(f"="*50)

print(f"Pipeline completed successfully with {len(bw_transactions_sorted)} BW transactions processed.")