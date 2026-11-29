# simulation.py
# Simulates flights with random cancellations to answer the business question:
# "How many seats go empty, and how much revenue do we lose, when passengers cancel?"
# The choice being tested is how many tickets to sell for a 40-seat plane.

import random
import matplotlib.pyplot as plt

SEATS = 40                  # seats on every plane (10 first class + 30 economy)
MIN_CANCEL_RATE = 0.00      # lowest chance that a passenger cancels on a flight
MAX_CANCEL_RATE = 0.20      # highest chance that a passenger cancels on a flight
AVERAGE_FARE = 180.00       # average price of one ticket
BUMP_COST = 300.00          # what we pay a passenger who has a ticket but no seat
TRIALS = 1000               # number of flights to simulate for each choice
TICKET_OPTIONS = [40, 42, 44, 46, 48]   # numbers of tickets to sell that we will test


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


# Simulates many flights. Returns the average empty seats, bumped passengers, and revenue.
def average_results(tickets_sold, trials):
    total_empty = 0
    total_bumped = 0
    total_revenue = 0
    for trial in range(trials):
        result = simulate_flight(tickets_sold)
        total_empty += result["empty"]
        total_bumped += result["bumped"]
        total_revenue += result["revenue"]
    return {
        "empty": total_empty / trials,
        "bumped": total_bumped / trials,
        "revenue": total_revenue / trials,
    }


# Tests each ticket level, prints a results table, and recommends the best one.
def run_simulation():
    results = []

    print(f"\nSimulating {TRIALS} flights for each ticket level...")
    print("Tickets   Avg empty seats   Avg bumped   Avg revenue")
    for tickets in TICKET_OPTIONS:
        average = average_results(tickets, TRIALS)
        results.append(average)
        print(f"{tickets:>5}   {average['empty']:>15.2f}   {average['bumped']:>10.2f}   ${average['revenue']:>10,.2f}")

    # Recommend the ticket level with the highest average revenue
    best = 0
    for i in range(len(TICKET_OPTIONS)):
        if results[i]["revenue"] > results[best]["revenue"]:
            best = i

    tickets = TICKET_OPTIONS[best]
    extra = tickets - SEATS
    if extra == 0:
        print("\nRecommendation: sell exactly 40 tickets. Overbooking does not pay off.")
    else:
        print(f"\nRecommendation: sell {tickets} tickets per flight ({extra} extra).")
        print(f"That earns about ${results[best]['revenue']:,.2f} per flight and leaves "
              f"{results[best]['empty']:.2f} seats empty on average.")
    print()

    # Chart the average revenue for each ticket level
    revenues = []
    for result in results:
        revenues.append(result["revenue"])

    plt.figure()
    plt.plot(TICKET_OPTIONS, revenues, marker="o")
    plt.title("Average Revenue per Flight by Tickets Sold")
    plt.xlabel("Tickets sold for a 40-seat flight")
    plt.ylabel("Average revenue per flight ($)")
    plt.xticks(TICKET_OPTIONS)
    plt.savefig("simulation_results.png")
    print("Chart saved as simulation_results.png.\n")
    plt.show()
