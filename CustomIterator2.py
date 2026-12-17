class TicketGenerator:
    def __init__(self, start, total_tickets):
        self.current = start
        self.end = start + total_tickets

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < self.end:
            ticket = f"TKT-{self.current}"
            self.current += 1
            return ticket

        raise StopIteration


tickets = TicketGenerator(1001, 4)

for ticket in tickets:
    print("Issued:", ticket)