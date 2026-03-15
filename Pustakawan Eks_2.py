### SIMULASI PERPUSTAKAAN SEDERHANA ###

### NAMA    : M. MUSTHOFA MASYHUR           DOSEN PENGAMPU  : MUHAMMAD AFFANDES, S.T, M.T.
### NIM     : 12550111055                   MATA KULIAH     : PEMROGRAMAN BERORIENTASI OBJEK
### KELAS   : B                             TUGAS           : 2

from Pustakawan_2 import Book, Member, Staff, BorrowTransaction


# KELAS BUKU

book_1 = Book ("Kalkulus Turunan dan Integral", "Ayub Subandi", "978-623-7131-84-7")
book_2 = Book ("Dasar Logika Pemrograman Komputer (Update Version)", "Abdul Kadir", "978-623-00-2729-1")
book_3 = Book ("Logika Pemrograman Java (Update Version)", "Abdul Kadir", "978-623-00-4739-8")
book_4 = Book ("Langkah Mudah Belajar Pemrograman C++ Untuk Pemula", "Nabila Chairunnisa", "978-623-51-5133-5")


# KELAS MEMBER

member_1 = Member("Abdul Malik", "AMK-0226-0151")
member_2 = Member("Muhammad", "MUH-0226-0009")
member_3 = Member("Zayn Ibrahim", "ZIM-0226-0086")
member_4 = Member("Aidil Rahman", "ARN-0226-0196")


# KELAS STAFF

staff_1 = Staff("Abdul Hamid", "STF-0226-01")
staff_2 = Staff("Ahmad Alif", "STF-0226-02")


# KELAS TRANSAKSI PEMINJAMAN-PENGEMBALIAN

transaction_1 = BorrowTransaction(book_1, member_1, staff_1) # Buku 1 dan 2 dipinjam oleh Abdul Malik
transaction_1.borrow_book(book_1, staff_1)

transaction_1 = BorrowTransaction(book_2, member_1, staff_1)
transaction_1.borrow_book(book_2, staff_1)
transaction_1.return_book(book_2, staff_1)                   # Abdul Malik mengembalikan buku 2 saja

transaction_2 = BorrowTransaction(book_1, member_2, staff_2) # Muhammad hendak meminjam buku 1
transaction_2.borrow_book(book_1, staff_2)

transaction_3 = BorrowTransaction(book_4, member_3, staff_2) # Buku 4 dikembalikan oleh Zayn tanpa meminjam
transaction_3.return_book(book_4, staff_2)