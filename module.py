from datetime import datetime
from datetime import date
import math
import camelcase
import pandas as pd
today = date.today()
month = datetime.month
day = datetime.day
time = datetime.now()
print(day)
print(int(math.sqrt(25)))
print(int(math.sqrt(9)))
print(int(math.sqrt(64)))
print(int(math.sqrt(100)))
print(math.pi)
print(math.e)
c=camelcase.CamelCase()
text = "hello world"
print(c.hump(text))
data = {'col1': [1, 2, 3], 'col2': ['A', 'B', 'C']}
df = pd.DataFrame(data)
print(df)