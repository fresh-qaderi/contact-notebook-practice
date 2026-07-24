class Contact:
    def __init__(self, firstname, lastname, status, number):
        self.firstname = firstname
        self.lastname = lastname
        self.status = status
        self.number = number

    def __str__(self):
        return f"{self.firstname} {self.lastname}  {self.status}  {self.number}"