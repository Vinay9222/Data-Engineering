list_emp = [
    {"Emp":"Vinay","Age":19,"Score":45},
    {"Emp":"Anay","Age":28,"Score":23},
    {"Emp":"Vishal","Age":23,"Score":34} 
]

print(sorted(list_emp, key=lambda x: x["Emp"]))