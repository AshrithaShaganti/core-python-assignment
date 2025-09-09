#taxi fare calculation
def calculate_fare(distance):
    base_fare = 50
    distance_fare = 10 * distance
    total = base_fare + distance_fare
    return total


trips = [5, 10, 3]

total_fare = 0
trip_number = 1

for distance in trips:
    fare = calculate_fare(distance)
    print("Trip", trip_number, ":", "$" + str(fare))
    total_fare = total_fare + fare
    trip_number = trip_number + 1

print("Total Fare:", "$" + str(total_fare))
