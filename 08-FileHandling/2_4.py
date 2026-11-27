employees_file = 'it_company.csv'
position_file = 'software_engineer.txt'

find_job_title = 'Software Engineer'

with open(employees_file, 'r', encoding='utf-8') as input_file:
    with open(position_file, 'w', encoding='utf-8') as output_file:
        for line in input_file:
            columns = line.strip().split(',')
            job_title = columns[2]
            if find_job_title == job_title:
                output_file.write(line)

print('Employees saved to', position_file)