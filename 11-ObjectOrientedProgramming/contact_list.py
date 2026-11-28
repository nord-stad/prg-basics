from contact import Contact

class Contact_List:
    def __init__(self):
        self.contacts = []          # array of Contact objects

    def add_contact(self, name, email, telephone):
        self.contacts.append(Contact(name, email, telephone))

    def display(self):
        print('CONTACT LIST')
        print('============')
        if len(self.contacts) == 0:
            print('No contacts.')
        for contact in self.contacts:
            print(contact)
