print("================================")
print("       MOVIE MAGIC")
print("  Smart Movie Ticket Booking")
print("================================")

movies = {
    1: ("Pushpa 2", 150),
    2: ("OG", 180),
    3: ("Devara", 120),
    4: ("Kalki 2898 AD", 200)
}

print("\nAvailable Movies:")

for number, movie in movies.items():
    print(number, "-", movie[0], "- Rs.", movie[1])

choice = int(input("\nSelect movie number: "))

if choice in movies:
    movie_name, price = movies[choice]

    seats = int(input("Enter number of tickets: "))
    total = seats * price

    print("\n======= BOOKING DETAILS =======")
    print("Movie:", movie_name)
    print("Tickets:", seats)
    print("Total Amount: Rs.", total)
    print("Booking Successful!")
    print("Thank you for choosing Movie Magic!")
else:
    print("Invalid movie selection!")