# simulation.py
# Simulates flights with random cancellations to answer the business question:
# "How many seats go empty, and how much revenue do we lose, when passengers cancel?"
# The choice being tested is how many tickets to sell for a 40-seat plane.

import random

SEATS = 40                  # seats on every plane (10 first class + 30 economy)
MIN_CANCEL_RATE = 0.00      # lowest chance that a passenger cancels on a flight
MAX_CANCEL_RATE = 0.20      # highest chance that a passenger cancels on a flight
AVERAGE_FARE = 180.00       # average price of one ticket
BUMP_COST = 300.00          # what we pay a passenger who has a ticket but no seat
TRIALS = 1000               # number of flights to simulate for each choice


# Simulates one flight. Returns the empty seats, bumped passengers, and revenue.
def simulate_flight(tickets_sold):
    # Each flight gets its own random cancellation rate
    cancel_rate = random.uniform(MIN_CANCEL_RATE, MAX_CANCEL_RATE)

    # Count how many ticketed passengers do not cancel
    showing_up = 0
    for passenger in range(tickets_sold):
        if random.random() >= cancel_rate:
            showing_up += 1

    # If more people show up than there are seats, the extras are bumped
    if showing_up > SEATS:
        bumped = showing_up - SEATS
        flying = SEATS
    else:
        bumped = 0
        flying = showing_up

    empty = SEATS - flying
    revenue = flying * AVERAGE_FARE - bumped * BUMP_COST

    return {"empty": empty, "bumped": bumped, "revenue": revenue}
