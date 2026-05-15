 # CMU411 PHONE DIRECTORY APPLICATION

from datetime import datetime


# CONTACT CLASS
class Contact:
    def __init__(self, name, phone, email="", address="", birthday=""):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address
        self.birthday = birthday
    
    def display(self):
        return f"Name: {self.name}\n  Phone: {self.phone}\n  Email: {self.email or 'N/A'}\n  Address: {self.address or 'N/A'}\n  Birthday: {self.birthday or 'N/A'}"
    
    def to_text(self):
        return f"{self.name}|{self.phone}|{self.email}|{self.address}|{self.birthday}"
    
    @staticmethod
    def from_text(line):
        parts = line.strip().split("|")
        if len(parts) >= 2:
            return Contact(parts[0], parts[1], 
                          parts[2] if len(parts) > 2 else "",
                          parts[3] if len(parts) > 3 else "",
                          parts[4] if len(parts) > 4 else "")
        return None


# PHONE DIRECTORY CLASS
class PhoneDirectory:
    def __init__(self):
        self.contacts = []
    
    def add_contact(self, name, phone, email="", address="", birthday=""):
        # Check for duplicate
        for c in self.contacts:
            if c.name.lower() == name.lower():
                print(f"Error: Contact '{name}' already exists.")
                return False
        
        contact = Contact(name, phone, email, address, birthday)
        self.contacts.append(contact)
        return True
    
    def delete_contact(self, name):
        for i, c in enumerate(self.contacts):
            if c.name.lower() == name.lower():
                self.contacts.pop(i)
                return True
        return False
    
    def search_by_name(self, name):
        for c in self.contacts:
            if c.name.lower() == name.lower():
                return c
        return None
    
    def search_by_phone(self, phone):
        for c in self.contacts:
            if phone in c.phone:
                return c
        return None
    
    def update_phone(self, name, new_phone):
        contact = self.search_by_name(name)
        if contact:
            contact.phone = new_phone
            return True
        return False
    
    def display_all(self):
        if not self.contacts:
            return "Phone directory is empty."
        
        output = "=" * 50 + "\n"
        output += "PHONE DIRECTORY - ALL CONTACTS\n"
        output += "=" * 50 + "\n"
        
        for i, c in enumerate(self.contacts, 1):
            output += f"\n[{i}] {c.display()}\n"
        
        return output
    
    def save_to_file(self, filename="contacts.txt"):
        try:
            with open(filename, 'w') as f:
                for c in self.contacts:
                    f.write(c.to_text() + "\n")
            return True
        except Exception as e:
            print(f"Error saving: {e}")
            return False
    
    def load_from_file(self, filename="contacts.txt"):
        try:
            self.contacts = []
            with open(filename, 'r') as f:
                for line in f:
                    contact = Contact.from_text(line)
                    if contact:
                        self.contacts.append(contact)
            return True
        except FileNotFoundError:
            return False
        except Exception as e:
            print(f"Error loading: {e}")
            return False
    
    def get_size(self):
        return len(self.contacts)


# MAIN PROGRAM
if __name__ == "__main__":
    print("CMU411 - PHONE DIRECTORY APPLICATION")
    print("=" * 50)
    
    # Create directory
    directory = PhoneDirectory()
    
    # Try to load existing contacts
    directory.load_from_file()
    
    # Add sample contacts
    directory.add_contact("Alice Smith", "555-0101", "alice@example.com", "123 Main St", "1990-05-15")
    directory.add_contact("Bob Johnson", "555-0102", "bob@example.com", "456 Oak Ave", "1985-03-22")
    directory.add_contact("Carol White", "555-0103", "carol@example.com", "789 Pine Rd", "1992-12-10")
    
    # Display all contacts
    print(directory.display_all())
    
    # Test search
    print("\nSearch for 'Alice Smith':")
    result = directory.search_by_name("Alice Smith")
    if result:
        print(result.display())
    
    # Test search by phone
    print("\nSearch for phone '555-0102':")
    result = directory.search_by_phone("555-0102")
    if result:
        print(result.display())
    
    # Display statistics
    print(f"\nTotal contacts: {directory.get_size()}")
    
    # Save to file
    print("\nSaving contacts...")
    directory.save_to_file()
    print("Contacts saved to contacts.txt")
    
    # Test delete
    print("\nDeleting Carol White...")
    directory.delete_contact("Carol White")
    print(f"Total contacts after delete: {directory.get_size()}")
    
    print("\n" + "=" * 50)
    print("Application ran successfully!")
    print("=" * 50)