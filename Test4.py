class Book:
    def __init__(self,title,author,is_borrowed):
            self.title = title
            self.author = author
            self.is_borrowed = is_borrowed
    
    def __init__(self,is_borrowed):
            self.is_borrowed = is_borrowed
            print("Book is borrowed.")
    
    def __init__(self,returned):
                self.is_returned = self.is_returned
                print("Book is returned.")
    
           
