from typing import List
class Library:
    def  __init__(self, city: str, street: str, zipcode: str, openhours: str, phone: str ) -> None:
        self.city = city
        self.street = street
        self.zipcode = zipcode
        self.openhours= openhours
        self.phone = phone

    def __str__(self) -> str:
        return(f"Biblioteka: {self.city}, {self.street}, {self.zipcode}, "
               f"Godzinyotwarcia: {self.openhours}, tel.:{self.phone}")
class Employee:
    def __init__(self, firstname: str, lastname: str, hiredate: str, birthdate: str, city: str, street: str, zipcode: str, phone: str) -> None:
        self.firstname= firstname
        self.lastname = lastname
        self.hiredate= hiredate
        self.birthdate= birthdate
        self.city= city
        self.street= street
        self.zipcode= zipcode
        self.phone= phone
    def __str__(self)->str:
            return(f"Pracownik:{self.firstname}, {self.lastname}, "
                   f"Zatrudniony: {self.hiredate},ur: {self.birthdate}, "
                   f"adres: {self.city}, {self.street}, {self.zipcode},tel: {self.phone}")


class Student:
    def __init__(self,name: str, marks: List[int]) -> None:
                self.name= name
                self.marks= marks
    def __str__(self)->str:
            average= sum(self.marks)/len(self.marks)
            return(f"Student:{self.name}, oceny:{self.marks},"
                       f"średnia: {average: if}")

class Book:
    def __init__(self,library: Library, publicationdate: str, authorname: str, authorsurname: str, numberofpages: int) -> None:
         self.library=library
         self.publicationdate= publicationdate
         self.authorname= authorname
         self.authorsurname= authorsurname
         self.numberofpages= numberofpages

    def __str__ (self)->str:
             return(f"Książka:{self.authorname}, {self.authorsurname},"
                    f"Rok wydania: {self.publicationdate},"
                    f"stron:{self.numberofpages},"
                    f"{self.library.city},{self.library.street}")


class Order:
    def __init__(self, employee: Employee, student: Student,books: List[Book], orderdate: str) -> None:
        self.employee= employee
        self.student= student
        self.books= books
        self.orderdate= orderdate
    def __str__(self)->str:
            books_str="\n   ".join(str(book) for book in self.books)
            return(f"Zamówienie z dnia {self.orderdate}\n"
            f"Pracownik: {self.employee.firstname}, {self.employee.lastname}\n"
            f"Student:{self.student.name}\n"
            f"Ksiązki:\n"
            f"{books_str}")
if __name__ == "__main__":
    library1=Library(
        city="Kraków",
        street="Krakowska 45",
        zipcode="87-345",
        phone="134-567-456",
        openhours="7:00-17:00",
    )
    library2=Library(
        city="Katowice",
        street="Katowicka 3",
        zipcode="90-800",
        phone="960-960-960",
        openhours="7:00-15:00",
    )

    employee1=Employee(firstname="Katarzyna", lastname="Kuzia", hiredate="13-09-2023" ,
                    birthdate="12-03-1978", city="Kraków", street="Krakowska 45", zipcode="87-345", phone="134-567-456")

    employee2=Employee( firstname="Jakub", lastname="Kowalski", hiredate="23-12-2023",
                    birthdate="19-02-1977", city="Katowice", street="Katowicka 3", zipcode='90-800',phone='960-960-960')

    employee3=Employee( firstname="Róża", lastname="Szymborska", hiredate="21-01-2023",
                    birthdate="13-09-1977", city="Katowice", street="Katowicka 3", zipcode='90-800', phone='960-960-960')

    student2 = Student(name="Kacper", marks=[50,50,60])
    student3 = Student(name="Nikodem", marks=[70,70,70])


    book1=Book(library1, publicationdate="04-04-2000", authorname="Wiesław", authorsurname="Szymik", numberofpages=398)
    book2=Book(library2,publicationdate="12-09-1999", authorname="Janina", authorsurname="Krupczata", numberofpages=499)
    book3=Book(library1, publicationdate="13-08-1987", authorname="Julia", authorsurname="Szymczak", numberofpages=469)
    book4=Book(library2, publicationdate="23-12-1985", authorname="Wojciech", authorsurname="Wojciechowski", numberofpages=442)
    book5=Book(library2, publicationdate="18-03-1909", authorname="Weronika", authorsurname="Weronkowa", numberofpages=142)


    order1 = Order(employee1,student2,books=[book1,book3,book4],orderdate="20-11-2024")
    order2 = Order(employee2,student3, books=[book3,book2,book1], orderdate="21-11-2024")

    print (order1)
    print()
    print (order2)



