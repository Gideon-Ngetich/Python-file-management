import json
import csv
from statistics import mean

try:
    # Read JSON file
    with open('students.json', 'r') as f:
        students = json.load(f)
    
    # Compute averages
    for student in students:
        if 'scores' in student and student['scores']:
            student['average'] = round(mean(student['scores']), 2)
        else:
            student['average'] = 0.00
    
    # Sort by average descending
    students_sorted = sorted(students, key=lambda x: x['average'], reverse=True)
    
    # Write to CSV
    with open('report.csv', 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['id', 'name', 'average'])
        for student in students_sorted:
            writer.writerow([student['id'], student['name'], student['average']])
    
    print("Report generated successfully.")

except FileNotFoundError:
    print("The file students.json is missing.")
except Exception as e:
    print(f"An error occurred: {str(e)}")