import os
import sys

RED = "\033[31m"
GREEN = "\033[32m"
RESET = "\033[0m"

class Cinema:
    def __init__(self):
        self.recliner = [False] * 24
        self.prime_left = [[False for _ in range(10)] for _ in range(8)]
        self.prime_right = [[False for _ in range(10)] for _ in range(8)]
        self.classic_left = [[False for _ in range(10)] for _ in range(8)]
        self.classic_right = [[False for _ in range(10)] for _ in range(8)]
        self.bill = 0

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_seat(self, is_booked):
        if is_booked:
            print(f"{RED}[1]{RESET}  ", end="")
        else:
            print(f"{GREEN}[0]{RESET}  ", end="")

    def display_seats(self):
        self.clear_screen()

        print("\n\t\t\t", end="")
        for i in range(24):
            print(f" {chr(ord('A') + i)}   ", end="")
        print("\n\n", end="")

        print("Recliner Seats: (INR. 500)\n0\t\t\t", end="")
        for seat in self.recliner:
            self.print_seat(seat)
        print("\n\n", end="")

        print("Prime Seats: (INR. 320)")
        for i in range(8):
            print(f"{i + 1}\t\t\t", end="")
            for seat in self.prime_left[i]:
                self.print_seat(seat)
            print("                    ", end="")
            for seat in self.prime_right[i]:
                self.print_seat(seat)
            print()
        print()

        print("Classic Seats: (INR. 220)")
        for i in range(8):
            print(f"{i + 9}\t\t\t", end="")
            for seat in self.classic_left[i]:
                self.print_seat(seat)
            print("                    ", end="")
            for seat in self.classic_right[i]:
                self.print_seat(seat)
            print()
        print("\n\n", end="")

        for j in range(5):
            print(" " * 72, end="")
            print("|", end="")
            if j == 2:
                print("   YOUR EYES HERE   ", end="")
            else:
                print(" " * 20, end="")
            print("|")

    def book_tickets(self, num_tickets):
        for i in range(num_tickets):
            while True:
                print(f"Which seat do you want? (Ticket {i + 1} of {num_tickets})")
                print("1. Recliner Seats (INR 500)")
                print("2. Prime Seats (INR 320)")
                print("3. Classic Seats (INR 220)")
                
                try:
                    seat_type = int(input())
                except ValueError:
                    print("Please enter a number.")
                    continue

                success = False
                if seat_type == 1:
                    success = self.book_recliner_seat()
                elif seat_type == 2:
                    success = self.book_prime_seat()
                elif seat_type == 3:
                    success = self.book_classic_seat()
                else:
                    print("Please enter a valid choice (1-3)")
                    continue
                
                if success:
                    if i < num_tickets - 1:
                        self.display_seats()
                    break

    def receipt(self):
        print(f"Your Total Bill is Rs. {self.bill}")

    def book_recliner_seat(self):
        column_input = input("Enter Column (A-X): ").upper()
        if not column_input: return False
        column = column_input[0]
        
        if column < 'A' or column > 'X': 
            print("Invalid column. Please enter a column between A and X.")
            return False
        
        idx = ord(column) - ord('A')
        
        if self.recliner[idx]:
            print("Seat already booked. Please book another.")
            return False
            
        self.recliner[idx] = True
        self.bill += 500
        return True

    def book_prime_seat(self):
        try:
            row = int(input("Enter row (1-8): "))
        except ValueError:
            print("Invalid input.")
            return False

        column_input = input("Enter column (A-J or O-X): ").upper()
        if not column_input: return False
        column = column_input[0]

        if row < 1 or row > 8:
            print("Invalid row. Please enter a row between 1 and 8 for Prime seats.")
            return False

        if 'A' <= column <= 'J':
            idx = ord(column) - ord('A')
            if self.prime_left[row - 1][idx]:
                print("Seat already booked. Please book another.")
                return False
            self.prime_left[row - 1][idx] = True
            self.bill += 320
            return True
            
        elif 'O' <= column <= 'X':
            idx = ord(column) - ord('O')
            if self.prime_right[row - 1][idx]:
                print("Seat already booked. Please book another.")
                return False
            self.prime_right[row - 1][idx] = True
            self.bill += 320
            return True
        else:
            print("Invalid column. Please enter a column between A-J or O-X.")
            return False

    def book_classic_seat(self):
        try:
            row = int(input("Enter row (9-16): "))
        except ValueError:
            print("Invalid input.")
            return False

        column_input = input("Enter column (A-J or O-X): ").upper()
        if not column_input: return False
        column = column_input[0]

        if row < 9 or row > 16:
            print("Invalid row. Please enter a row between 9 and 16 for Classic seats.")
            return False

        array_row = row - 9

        if 'A' <= column <= 'J':
            idx = ord(column) - ord('A')
            if self.classic_left[array_row][idx]:
                print("Seat already booked. Please book another.")
                return False
            self.classic_left[array_row][idx] = True
            self.bill += 220
            return True
            
        elif 'O' <= column <= 'X':
            idx = ord(column) - ord('O')
            if self.classic_right[array_row][idx]:
                print("Seat already booked. Please book another.")
                return False
            self.classic_right[array_row][idx] = True
            self.bill += 220
            return True
        else:
            print("Invalid column. Please enter a column between A-J or O-X.")
            return False


def display_welcome_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"Welcome to {RED}Hunar's Cinema Hall{RESET}")
    input("Press Enter To Continue...")
    os.system('cls' if os.name == 'nt' else 'clear')

def get_ticket_count():
    try:
        tickets = int(input("How many tickets do you want to book? "))
        return tickets
    except ValueError:
        return 0

def select_hall():
    print("What hall would you like to book?")
    print("1. Hall C1")
    print("2. Hall C2")
    print("3. Hall C3")
    print("4. Premium Hall")
    try:
        return int(input())
    except ValueError:
        return 0

def main():
    display_welcome_screen()

    c1 = Cinema()
    c2 = Cinema()
    c3 = Cinema()
    premium = Cinema()

    c1.display_seats()

    hall_choice = select_hall()
    num_tickets = get_ticket_count()

    selected_cinema = None

    if hall_choice == 1:
        selected_cinema = c1
    elif hall_choice == 2:
        selected_cinema = c2
    elif hall_choice == 3:
        selected_cinema = c3
    elif hall_choice == 4:
        selected_cinema = premium
    else:
        print("Invalid hall selection. Please restart the program.")

    if selected_cinema:
        selected_cinema.display_seats()
        selected_cinema.book_tickets(num_tickets)
        selected_cinema.display_seats()
        selected_cinema.receipt()

    print("Thank you for booking with Hunar's Cinema Hall!")
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()