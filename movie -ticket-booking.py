
movies = {
    "1": {"name": "Alpha", "price": 250},
    "2": {"name": "Dhurandar", "price": 200},
    "3": {"name": "spiderman:brand new day", "price": 300}
}

bookings = []

while True:
    print("\n===== Movie Ticket Booking =====")
    print("1. Alpha-250")
    print("2. Dhurandar-200")
    print("3. Spiderman:brand new day-300")
    print("4. Booking History")
    print("5. Exit")

    choice = input("Select movie: ")

    if choice == "5":
        print("Thank you! Visit again.")
        break

    elif choice == "4":
        print("\n===== Booking History =====")

        if len(bookings) == 0:
            print("No bookings available!")

        else:
            for booking in bookings:
                print("\nCustomer Name:", booking["customer"])
                print("Movie:", booking["movie"])
                print("Tickets:", booking["tickets"])
                print("Total Price: rupees-", booking["total"])

    elif choice in movies:
        movie = movies[choice]

        print("You selected:", movie["name"])

        customer_name = input("Enter customer name: ")
        tickets = int(input("Enter number of tickets: "))

        total = tickets * movie["price"]

        print("\n===== Booking Details =====")
        print("Movie:", movie["name"])
        print("Tickets:", tickets)
        print("Total price: rupees-", total)
        print("Booking successfully!")
        
        booking = {
            "customer": customer_name,
            "movie": movie["name"],
            "tickets": tickets,
            "total": total
        }

        bookings.append(booking)

    else:
        print("Invalid Choice!")
