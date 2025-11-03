# /workspaces/talend/person.py

class Person:
    def __init__(self, name: str, password: str):
        self.name = name
        self._password = password  # simple stored password

    def check_password(self, attempt: str) -> bool:
        return attempt == self._password


if __name__ == "__main__":
    # example usage: create a person with a password
    
    person = Person("Alice", "s3cr3t")

    # verify password (example)
    print("Password correct:", person.check_password("s3cr3t"))

    # simple count from 1 to 10
    for i in range(1, 11):
        print(i)