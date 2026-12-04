import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

data = {
    "Name": ["shreenidhi", "raksha", "reshma", "anku"],
    "Marks": [85, 90, 78, 95]
}

df = pd.DataFrame(data)

sns.barplot(x="Name", y="Marks", data=df)

plt.title("Student Marks Analysis")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.show()