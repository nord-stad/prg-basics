import re

ADDRESS = r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+'

with open('email.txt', 'r', encoding='utf-8') as file:
    email = file.read()

def email_sender(email):
    match = re.search(r'^From:.*?(' + ADDRESS + ')', email, re.MULTILINE)
    return match.group(1) if match else None

def email_recipient(email):
    match = re.search(r'^To:.*?(' + ADDRESS + ')', email, re.MULTILINE)
    return match.group(1) if match else None

def email_subject(email):
    match = re.search(r'^Subject:\s*(.*)$', email, re.MULTILINE)
    return match.group(1).strip() if match else None

def email_body(email):
    match = re.search(r'\n\s*\n(.*)', email, re.DOTALL)
    return match.group(1).strip() if match else None

print('Sender:', email_sender(email))
print('Recipient:', email_recipient(email))
print('Subject:', email_subject(email))
print('Body:')
print(email_body(email))