import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data = {
    'Subjects': ['Math', 'Physics', 'Chemistry', 'Biology', 'English'],
    'Marks': [85, 78, 92, 74, 88]
}

df = pd.DataFrame(data)

plt.figure()
plt.bar(df['Subjects'], df['Marks'], color='skyblue')
plt.title("Bar Chart - Subject Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

plt.figure()
plt.plot(df['Subjects'], df['Marks'], marker='o', color='green')
plt.title("Line Chart - Subject Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()


plt.figure()
plt.pie(df['Marks'], labels=df['Subjects'], autopct='%1.1f%%')
plt.title("Pie Chart - Marks Distribution")
plt.show()


plt.figure()
plt.step(df['Subjects'], df['Marks'], where='mid', color='red')
plt.title("Stair Plot - Subject Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

plt.figure()
plt.hist(df['Marks'], bins=5, color='purple', edgecolor='black')
plt.title("Histogram - Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()