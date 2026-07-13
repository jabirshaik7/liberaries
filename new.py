#Write a Python program to generate a random number between 1 and 100.

import random

num = random.randint(1, 100)

print("Random Number:", num)

#Write a Python program to calculate the square root of a number.

import math

num = 64

result = math.sqrt(num)

print("Square Root:", result)

#Write a Python program to display the current date and time.

from datetime import datetime

current_time = datetime.now()

print("Current Date and Time:", current_time)

#Write a Python program to calculate the average of numbers using the statistics module.

import statistics

numbers = [10, 20, 30, 40, 50]

average = statistics.mean(numbers)

print("Average:", average)

#Write a Python program to create an array and multiply all elements by 2 using NumPy.

import numpy as np

arr = np.array([10, 20, 30, 40])

result = arr * 2

print("Original Array:", arr)
print("Result:", result)

#Write a Python program to create and display student data using Pandas.

import pandas as pd

data = {
    "Name": ["Rahul", "Amit", "Sara"],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)

print(df)

#Write a Python program to count the frequency of list elements using Counter.

from collections import Counter

numbers = [1, 2, 2, 3, 1, 2, 4]

result = Counter(numbers)

print(result)

#Write a Python program to convert a Python dictionary into JSON.

import json

student = {
    "name": "Rahul",
    "age": 21,
    "course": "Python"
}

result = json.dumps(student)

print(result)

#Write a Python program to create a simple line graph using Matplotlib.

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]

plt.plot(x, y)

plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.title("Simple Line Graph")

plt.show()

#Write a Python program to create a simple web application using Flask.

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Python Flask"

if __name__ == "__main__":
    app.run(debug=True)