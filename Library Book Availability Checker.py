books = ["harry potter", "the jungle book", "matilda", "alice in wonderland", "the little prince"]
copy_counts = [5, 0, 8, 3, 6]
inventory = {book: count for book, count in zip(books, copy_counts)}

print("Full Library Inventory:", inventory)
available_books = [book for book in books if inventory[book] > 0]
print("Available Books:", available_books)

chosen_book = input("Which book do you want to borrow? ").lower()
if chosen_book not in inventory or inventory[chosen_book] == 0:
    print(chosen_book, "is unavailable! Stopping the checker.")
    exit()
late_fees = [10, 15, 5, 20, 12]

fee_increase = int(input("Enter the amount to increase every late fee: "))
updated_fees = list(map(lambda fee: fee + fee_increase, late_fees))
print("Updated Late Fees:", updated_fees)

book_details = list(zip(books, copy_counts, updated_fees))
print("Book Details:", book_details)
book_index = books.index(chosen_book)
chosen_fee = updated_fees[book_index]
print("Late fee for", chosen_book, "is:", chosen_fee)

inventory[chosen_book] = inventory[chosen_book] - 1
print(chosen_book, "borrowed successfully!")
print("Remaining Copies:", inventory[chosen_book])
print("")
print("==========LIBRARY BOOK AVAILABILITY CHECKER==========")
print("book borrowed:", chosen_book)
print("late fee:", chosen_fee)
print("updated inventory:", inventory)
print("=====================================================")