# all the functions are here so that python reads the function and knows them then just have to run when called
import json
books_dict={}
def add_book():
    print("\nAdding books to library")
    while True:
        book=input("name of the book")
        author=input("enter the author name")
        available=input("is the book available? (yes/no)")
        if available not in ["yes","no"]:
            print("you have something invalid please try again")
            continue
        if not book or not author or not available:
            print("please enter all the details")
        else:
            books_dict[book] = {"author": author, "available": available}
            with open ("book.json","w") as f:     
                json.dump(books_dict,f,indent=4)
                break

def view_books():
    print("\nViewing books in library")
    with open ("book.json","r") as f:
        book_dict=json.load(f)  # here the json file is loaded into the books_dict so that it can be used in the program           
        print(book_dict)
    if book_dict  == {}:
        print("no books in library")

def search_book():
    with open ("book.json","r") as f:
        books_dict=json.load(f)  # here the json file is loaded into the books_dict so that it can be used in the program
    print("\nSearching for a book")
    if books_dict=={}:
        print("no books in library")
        return
    name=input("enter the name of the book:-")
    for book, details in books_dict.items():          # [in] checks the keys of the dictionary and [items()] return a view object that display a list of key-value tuple pairs
        if book == name:
            print(f"Book: {book} ,details:- {details['author']}, available: {details['available']}")
            return
        else:
            print("book not found")
            return
        
        
def remove_book():
    with open ("book.json","r") as f:
        books_dict=json.load(f)  # here the json file is loaded into the books_dict so that it can be used in the program
    print("\nRemoving a book from library")
    remove=input("enter the name of the book to remove:-")
    if remove in books_dict:             # the [in] checks only the keys of the dictionary and its easy to track 
        del books_dict[remove]           # the [del] statement is used to delete the key-value pair from the dictionary
        print(f"{remove} has been removed from the library")
    else:
        print("Book not found")

issue_list={}
def issue_book():  # here the json file is loaded into the issue_list so that it can be used in the program
    book=input("enter the name of the book to issue:-")
    if book in books_dict:
        if books_dict[book]["available"] == "yes":
            books_dict[book]["available"] = "no"  # here the value of the key "available" is changed to "no" to indicate that the book is issued
            name=input("name of the person")
            print("date should be in the format dd/mm/yyyy")
            date=input("date of issue")
            issue_list[book] = {"person": name, "date": date}
            with open("issue.json","w") as f:
                    json.dump(issue_list,f,indent=4)
            print(f"{book} has been issued by {name} on {date}")
    else:
        print("Book not available")

def return_book():
    with open("issue.json","r") as f:
        issue_list=json.load(f)  # here the json file is loaded into the issue_list so that it can be used in the program
    book=input("issued book name:")

    if book in issue_list:
        del issue_list[book]
        books_dict[book]["available"] = "yes"
        print("successfully returned")
    else:
        print("book not issued")


# the main menu function will call all the other functions(its here cause it handles all other functions and python already knows the other functions)
def main_menu():
    while True:
        print("\nmain menu")
        print("1. Add Book")
        print("2. View Books")
        print("3. search book")
        print("4. remove book")
        print("5. issue book")
        print("6. return book")
        print("enter 0 to save and exit")
        try:                            # used try and except to handle the error if user enters a string instead of number and not to crash
            value=int(input("enter your choice:"))
        except ValueError:
            print("Invalid choice. Please enter a number.")
            continue                    # here continue is used to go back to the start of the loop and ask for input again
        if value==1:
            add_book()
        elif value==2:
            view_books()
        elif value==3:
            search_book()
        elif value==4:
            remove_book()
        elif value==5:
            issue_book()
        elif value == 6:
            return_book()
        elif value==0:
            with open ("book.json","w") as f:     
                json.dump(books_dict,f,indent=4)
            with open("issue.json","w") as f:     
                json.dump(issue_list,f,indent=4)
            print("program exits....")
            break
        else:
            print("Invalid choice. Please try again.")

print("\nWelcome to my library")
main_menu()