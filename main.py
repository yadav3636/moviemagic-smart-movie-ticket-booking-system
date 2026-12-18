Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# Movie Magic - Smart Movie Ticket Booking System

print("=" * 45)
print("       MOVIE MAGIC TICKET BOOKING")
print("=" * 45)

# Available movies
movies = {
    1: {"name": "Pushpa 2", "price": 150},
    2: {"name": "Salaar", "price": 150},
    3: {"name": "Kalki 2898 AD", "price": 150},
    4: {"name": "Devara", "price": 150}
}

print("\nAvailable Movies:")

for key, movie in movies.items():
    print(f"{key}. {movie['name']} - Rs. {movie['price']}")
... 
... # Movie selection
... try:
...     choice = int(input("\nSelect Movie (1-4): "))
... 
...     if choice not in movies:
...         print("Invalid movie selection!")
...     else:
...         selected_movie = movies[choice]
... 
...         print("\nSelected Movie:", selected_movie["name"])
... 
...         # Ticket booking
...         tickets = int(input("Enter number of tickets: "))
... 
...         if tickets <= 0:
...             print("Please enter a valid ticket quantity!")
... 
...         else:
...             price = selected_movie["price"]
...             total = tickets * price
... 
...             print("\n" + "=" * 45)
...             print("           BOOKING DETAILS")
...             print("=" * 45)
... 
...             print("Movie Name:", selected_movie["name"])
...             print("Ticket Price: Rs.", price)
...             print("Number of Tickets:", tickets)
...             print("Total Amount: Rs.", total)
... 
...             print("\nBooking Successful!")
...             print("Thank you for booking with Movie Magic!")
... 
...             print("=" * 45)
...             print("       ENJOY YOUR MOVIE!")
...             print("=" * 45)
... 
... except ValueError:
