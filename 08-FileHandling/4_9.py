import csv

file_name = 'it_company.csv'
job_title = 'Graphic Designer'

print('GRAPHIC DESIGNERS')
print('=================')

with open(file_name, 'r', encoding='utf-8', newline='') as file:
    reader = csv.DictReader(file)      # the first row (header) gives column names
    for row in reader:
        if row['Job Title'] == job_title:
            print(row['First Name'] + ' ' + row['Last Name'] + ',' + row['Email'])