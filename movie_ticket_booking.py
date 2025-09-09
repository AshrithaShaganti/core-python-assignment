
#4. Movie Ticket Booking System

def book_seat(booked_seats, seat, total_seats):
    if seat < 1 or seat > total_seats:
        print(f"Seat {seat} is invalid.")
    elif seat in booked_seats:
        print(f"Seat {seat} is already booked.")
    else:
        booked_seats.append(seat)
        print(f"Seat {seat} booked successfully.")
    return booked_seats


def cancel_seat(booked_seats, seat):
    if seat in booked_seats:
        booked_seats.remove(seat)
        print(f"Seat {seat} cancelled successfully.")
    else:
        print(f"Seat {seat} was not booked.")
    return booked_seats


def available_seats(total_seats, booked_seats):
    return [seat for seat in range(1, total_seats + 1) if seat not in booked_seats]


total_seats = 10
booked_seats = [2, 5, 7]
book_seat_number = 3
cancel_seat_number = 5

booked_seats = book_seat(booked_seats, book_seat_number, total_seats)
booked_seats = cancel_seat(booked_seats, cancel_seat_number)
available = available_seats(total_seats, booked_seats)

print("Available seats:", available)
