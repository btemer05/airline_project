# Summit Air Flight Booking App

## Business Problem
Summit Air is a small regional airline flying out of Missoula. Every plane
holds 40 passengers: 10 first class seats and 30 economy seats. Staff track
bookings in a spreadsheet and cannot easily see how full each flight is or
how much money cancellations cost. This app lets an agent view flights, book
and cancel seats, and add new flights.

## Business Question
How many seats go empty, and how much revenue do we lose, when passengers cancel?

## How to Run
1. Open the project folder in VS Code
2. Run `main.py`
3. Choose an option from the menu

## Menu Options
1. View flights
2. Book a passenger
3. Run cancellation simulation
4. Add a new flight
5. Booking report
6. Charts
7. Save and exit

## Files
- `main.py` - runs the menu loop and shows the menu
- `airline.py` - loads, saves, views, adds, and books flights and bookings
- `reports.py` - builds the revenue totals, the text report, and the charts
- `simulation.py` - simulates flights with random cancellations and recommends how many tickets to sell
- `flights.csv` - flight prices and booked seats
- `bookings.csv` - bookings that have been recorded
- `revenue_by_flight.png` - bar chart of revenue for each flight
- `empty_seats_by_flight.png` - bar chart of empty seats on each flight
- `simulation_results.png` - line chart of average revenue for each number of tickets sold

## Charts

![Total revenue by flight](revenue_by_flight.png)

BOS earns the most revenue from the bookings recorded so far, which shows where our money comes from.

![Empty seats by flight](empty_seats_by_flight.png)

BOS and KAH have the most empty seats, so those flights are where we lose the most possible revenue.

## Simulation

**Question:** How many tickets should Summit Air sell for a 40-seat flight to earn the most revenue when passengers cancel?

**What is random:** Each simulated flight gets its own cancellation rate between 0% and 20%. Then each ticketed passenger cancels with that chance.

**What was measured:** For each flight, the empty seats, the passengers bumped (ticketed but no seat), and the revenue. Revenue is the fares from passengers who fly minus a $300 payment for each bumped passenger.

**Choices tested:** Selling 40, 42, 44, 46, and 48 tickets. Each choice was simulated for 1,000 flights and the results were averaged.

![Average revenue per flight by tickets sold](simulation_results.png)

**Recommendation:** Sell 42 tickets per flight. It earns about $6,650 per flight, the highest of the five choices. Selling 40 leaves about 4 seats empty on average. Selling 44 leaves fewer seats empty but bumps more passengers (about 1 per flight), which costs more than the extra fares bring in. Past 44 tickets, revenue drops quickly.

**Assumption:** Every ticket sells for the same average fare of $180, and passengers cancel independently of each other. These numbers are estimates, so real results could differ.

## Author
Bennet Temer
