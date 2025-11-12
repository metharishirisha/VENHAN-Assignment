# main.py
from src.library import Library
from datetime import datetime
import sys

def prompt(msg: str) -> str:
    try:
        return input(msg)
    except (KeyboardInterrupt, EOFError):
        print("\nExiting...")
        sys.exit(0)

def print_book(b):
    print(f"Title: {b.title} | Author: {b.author} | ISBN: {b.isbn} | Genre: {b.genre} | Qty: {b.quantity}")

def print_borrower(br):
    print(f"Name: {br.name} | Contact: {br.contact} | ID: {br.membership_id}")
    if br.borrowed:
        print("  Borrowed:")
        for r in br.borrowed:
            print(f"    - ISBN: {r.book_isbn} | Due: {r.due_date.date()} | Overdue: {r.is_overdue()}")

def seed_demo(lib: Library):
    lib.add_book("The Pragmatic Programmer", "Andrew Hunt", "9780201616224", "Programming", 3)
    lib.add_book("Clean Code", "Robert C. Martin", "9780132350884", "Programming", 2)
    lib.add_book("To Kill a Mockingbird", "Harper Lee", "9780061120084", "Fiction", 1)
    a = lib.add_borrower("Alice", "alice@example.com")
    b = lib.add_borrower("Bob", "bob@example.com")
    lib.borrow_book(b.membership_id, "9780061120084")

def main():
    lib = Library()
    seed_demo(lib)

    menu = """
VENHAN Library - Python
1) List books
2) Search books
3) Add book
4) Update book
5) Remove book
6) List borrowers
7) Add borrower
8) Borrow book
9) Return book
10) List overdue
0) Exit
> """

    while True:
        choice = prompt(menu).strip()
        if choice == '0': break
        if choice == '1':
            books = lib.list_books()
            if not books: print("No books.")
            for b in books: print_book(b)
        elif choice == '2':
            t = prompt("Title (partial): ").strip()
            a = prompt("Author (partial): ").strip()
            g = prompt("Genre (partial): ").strip()
            results = lib.search_books(title=t or None, author=a or None, genre=g or None)
            if not results: print("No matches.")
            for r in results: print_book(r)
        elif choice == '3':
            title = prompt("Title: ").strip()
            author = prompt("Author: ").strip()
            isbn = prompt("ISBN: ").strip()
            genre = prompt("Genre: ").strip()
            try:
                qty = int(prompt("Quantity: ").strip())
            except ValueError:
                print("Invalid quantity.")
                continue
            lib.add_book(title, author, isbn, genre, qty)
            print("Book added/updated.")
        elif choice == '4':
            isbn = prompt("ISBN to update: ").strip()
            b = lib.find_book_by_isbn(isbn)
            if not b:
                print("Not found.")
                continue
            title = prompt(f"Title [{b.title}]: ").strip() or b.title
            author = prompt(f"Author [{b.author}]: ").strip() or b.author
            genre = prompt(f"Genre [{b.genre}]: ").strip() or b.genre
            qty_str = prompt(f"Quantity [{b.quantity}]: ").strip()
            try:
                qty = int(qty_str) if qty_str else b.quantity
                lib.update_book(isbn, title=title, author=author, genre=genre, quantity=qty)
                print("Updated.")
            except ValueError:
                print("Invalid quantity.")
        elif choice == '5':
            isbn = prompt("ISBN to remove: ").strip()
            ok = lib.remove_book(isbn)
            print("Removed." if ok else "Failed to remove.")
        elif choice == '6':
            brs = lib.list_borrowers()
            if not brs: print("No borrowers.")
            for br in brs: print_borrower(br)
        elif choice == '7':
            name = prompt("Name: ").strip()
            contact = prompt("Contact: ").strip()
            br = lib.add_borrower(name, contact)
            print(f"Added. ID: {br.membership_id}")
        elif choice == '8':
            mid = prompt("Membership ID: ").strip()
            isbn = prompt("ISBN: ").strip()
            ok, msg = lib.borrow_book(mid, isbn)
            print(msg)
        elif choice == '9':
            mid = prompt("Membership ID: ").strip()
            isbn = prompt("ISBN: ").strip()
            ok, msg = lib.return_book(mid, isbn)
            print(msg)
        elif choice == '10':
            overdue = lib.list_overdue()
            if not overdue: print("No overdue.")
            for br, rec in overdue:
                print(f"{br.name} (ID:{br.membership_id}) | ISBN: {rec.book_isbn} | Due: {rec.due_date.date()} | Days overdue: {rec.days_overdue()}")
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
