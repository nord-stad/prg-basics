file_name = 'it_company.csv'

find_job_title = 'Software Engineer'

with open(file_name, 'r', encoding='utf-8') as file:
    number = 1
    for line in file:
        columns = line.strip().split(',')
        job_title = columns[2]
        if find_job_title == job_title:
            print(str(number) + '. ' + line.strip())
            number += 1
