class MyFirstClass():
    print("Who wrote this?")
    index = "Author-Book"
    def handle_book(self,author,book):
        print(MyFirstClass.index)
        print(author + "  wrote the book " + book)

whoddunit = MyFirstClass()
whoddunit.handle_book("Chinua Achabe","Things Fall Apart")