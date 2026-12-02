# Summit Air Flight Booking App

## Business Problem

Summit Air is a small regional airline flying out of Missoula. Every plane holds 40 passengers: 10 first class seats and 30 economy seats. Summit Air has no workable sales front end. Agents sell seats through a spreadsheet, so they cannot quickly see availability, book a passenger, or track revenue. This app gives agents a simple front end to view flights, book passengers, add new flights, and see reports and charts.

## Business Question

How many seats go empty, and how much revenue do we lose, when passengers cancel?

## How to Run

1. Clone the repository:

   ```
   git clone https://github.com/btemer05/airline_project.git
   cd airline_project
   ```

2. Install the library this app uses:

   ```
   pip install matplotlib
   ```

3. Run the app (use `python3` on a Mac):

   ```
   python main.py
   ```

4. Choose an option from the menu. Choose 7 to save and exit.

## Menu Options

1. View Flights - shows every flight, its prices, and the seats left in each class
2. Book Passenger - books a passenger on a flight in first class or economy
3. Run Cancellation Simulation - tests how many tickets to sell and saves a chart
4. Add Flight - adds a new flight, or updates the prices of an existing one
5. Booking Report - prints the number of bookings, revenue, and the top flight
6. Charts - saves and shows the revenue and empty seats charts
7. Save and Exit - saves all data to the CSV files and closes the app

## Files

- `main.py` - shows the menu and runs the menu loop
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

This chart shows the owner that BOS earns the most revenue, while KAH and ATH earn the least.

![Empty seats by flight](empty_seats_by_flight.png)

This chart shows the owner that ATH and KAH have the most empty seats, so those flights lose the most possible revenue.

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
