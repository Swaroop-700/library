class Book:
    def __init__(self,title,author,ISBN):
        self.title=title
        self.author=author
        self.ISBN=ISBN
        self.is_book_available=True
    def check_availability(self):
        if self.is_book_available == True:
            return (f'Is my Book available : {self.is_book_available}')
        else:
            return (f'Is my Book available : {self.is_book_available}')   
    def borrow_book(self):
        if self.is_book_available == True:
            self.is_book_available = False  
            return "Book is borrowed successfully."  
    def return_book(self):
        if self.is_book_available == False:
            self.is_book_available =True
            return "Book returned successfully"
        
        
class Member:
    def __init__(self,member_ID,name):
        self.member_ID=member_ID
        self.name=name
        self.borrowed_books_list=[]
    def  take_book(self,book):
        result=book.borrow_book()
        if result == "Book is borrowed successfully.":
            self.borrowed_books_list.append(book)
        return result    
    def return_book(self, book):
        if book in self.borrowed_books_list:
            result = book.return_book()
            if result == 'Book returned successfully':
                self.borrowed_books_list.remove(book)
            return result
        else:
            return 'This book was not borrowed by this member.'
        

lib=Book("bible","jesus","world")
aans=lib.check_availability()
print(aans)   
member1 = Member("001", "John Doe")
print(member1.take_book(lib))         
member2 = Member("002", "John the wall")
print(member2.take_book(lib))  























































































































































































































































     
    
