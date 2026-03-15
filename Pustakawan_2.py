### SIMULASI PERPUSTAKAAN SEDERHANA ###

### NAMA    : M. MUSTHOFA MASYHUR           DOSEN PENGAMPU  : MUHAMMAD AFFANDES, S.T, M.T.
### NIM     : 12550111055                   MATA KULIAH     : PEMROGRAMAN BERORIENTASI OBJEK
### KELAS   : B                             TUGAS           : 2

# KELAS BOOK

class Book:
    def __init__(self, title, author, isbn):
        self.__title = title
        self.__author = author
        self.__isbn = isbn
        self.__is_borrowed = False

    def borrow (self):
        if not self.__is_borrowed:
            self.__is_borrowed = True
            print(f"Buku '{self.__title}' - '{self.__author}' berhasil dipinjam!!")

        else:
            print(f"Buku '{self.__title}' - '{self.__author}' tidak tersedia!!")
    
    def return_book (self):
        self.__is_borrowed = False
        print(f"Buku '{self.__title}' - '{self.__author}' berhasil dikembalikan!!")

    def get_info (self):
        return self.__is_borrowed
    
    def get_title (self):
        return self.__title
    
    def get_author (self):
        return self.__author
    

# KELAS MEMBER

class Member:
    def __init__(self, name, member_id):
        self.__name = name
        self.__member_id = member_id
        self.borrowed_books = []

    def get_name (self):
        return self.__name
    
    def add_transaction (self, transaction):
        self.borrowed_books.append(transaction)
        print(f"Daftar pinjam '{self.__name}' telah diperbarui")

    def remove_transaction (self, transaction):
        if transaction in self.borrowed_books:
            self.borrowed_books.remove(transaction)
            print(f"Daftar pinjam '{self.__name}' telah dihapus")


# KELAS STAFF

class Staff:
    def __init__(self, name, staff_id):
        self.__name = name
        self.__staff_id = staff_id

    def get_name (self):
        return self.__name
    

# KELAS TRANSAKSI PEMINJAMAN-PENGEMBALIAN

class BorrowTransaction:
    def __init__(self, book: Book, member: Member, staff: Staff):
        self.__book = book
        self.__member = member
        self.__staff = staff
        self.__borrow_date = "19-02-2026"
        self.__returned = False
    
    def borrow_book (self, book: Book, staff: Staff):
        print(" ")
        print("Mengecek Status...")
        print(" ")

        if book.get_info() == False:
            print("=== BUKTI PEMINJAMAN BUKU ===")
            print(" ")
            print(f"Tanggal: {self.__borrow_date}")
            book.borrow()
            self.__member.add_transaction(self)
            self.__returned = False
            print(" ")
            print(f"BERHASIL: '{staff.get_name()}' memproses peminjaman '{book.get_title()}'")
            print(" ")
            print("=== TERIMA KASIH ===")

        else:
            print(" ")
            print(f"GAGAL: Buku ini sedang dipinjam oleh orang lain!")

    
    def return_book (self, book: Book, staff: Staff):
        print(" ")
        print("Mengecek Status...")
        print(" ")

        if book.get_info() == True:
            if self in self.__member.borrowed_books:
                print("=== BUKTI PENGEMBALIAN BUKU ===")
                print(" ")
                print(f"Tanggal: {self.__borrow_date}")
                book.return_book()
                self.__member.remove_transaction(self)
                self.__returned = True
                print(" ")
                print(f"BERHASIL: '{staff.get_name()}' memproses pengembalian '{book.get_title()}'")

            else:
                print(" ")
                print(f"GAGAL: '{self.__member.get_name()}' tidak meminjam buku ini!!")

        else:
                print(" ")
                print(f"GAGAL: Buku ini sudah ada di rak!")