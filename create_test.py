import pandas as pd

data = {
    "Name": ["John", "Anna", "John", "Mike", None],
    "Age": [25, 30, 25, 22, None],
    "City": ["London", "Paris", "London", "Berlin", None],
}

df = pd.DataFrame(data)

df.to_excel("input/data.xlsx", index=False)

print("Test file created!")