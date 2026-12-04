import matplotlib.pyplot as plt

students = ["shreenidhi", "raksha", "reshma", "anku"]
marks = [85, 90, 78, 95]

plt.bar(students, marks)

plt.title("Student Marks Analysis")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.show()