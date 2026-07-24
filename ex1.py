from dotenv import load_dotenv
print(load_dotenv())

import os
person=os.getenv("name")
age=os.getenv("age")
city=os.getenv("city")

print(person )
print(age)
print(city)