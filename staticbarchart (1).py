import matplotlib.pyplot as plt

categories = ['A', 'B', 'C', 'D', 'E']
values = [12, 25, 18, 30, 22]

plt.bar(categories, values)
plt.title("Static Bar Chart")
plt.xlabel("Categories")
plt.ylabel("Values")
plt.show()
