import numpy as np
data_type = [('name', 'S15'), ('year', int), ('height', float)]
student_details = [('Kumail', 4, 120.3), ('Ali', 13, 192.193), ('James', 8, 177.5), ('Mason', 7, 167.67)]
students = np.array(student_details, dtype=data_type)
print("Original array:")
print(students)
print("Sort by height:")
print(np.sort(students, order='height'))
