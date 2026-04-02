import os

RED = "\033[31m"
GREEN = "\033[32m"
RESET = "\033[0m"


class Cinema:
    def __init__(self):
        self.recliner = [False] * 24
        self.primeLeft = [[False] * 10 for _ in range(8)]
        self.primeRight = [[False] * 10 for _ in range(8)]
        self.classicLeft = [[False] * 10 for _ in range(8)]
        self.classicRight = [[False] * 10 for _ in range(8)]
        self.bill = 0

    def clear(self):
        os.system("cls" if os.name == "nt" else "clear")

    def print_seat(self, booked):
        if booked:
            print(f"{RED}[1]{RESET}", end="  ")
        else:
            print(f"{GREEN}[0]{RESET}", end="  ")

    def display_seats(self):
        self.clear()

        print("\n\t\t\t", end="")
        for i in range(24):
            print(f" {chr(ord('A') + i)}  ", end="")
        print("\n")

        # Recliner
        print("Recliner Seats (INR 500)")
        print("0\t\t\t", end="")
        for seat in self.recliner:
            self.print_seat(seat)
        print("\n")

        
        print("Prime Seats (INR 320)")
        for i in range(8):
            print(f"{i+1}\t\t\t", end="")
            for seat in self.primeLeft[i]:
                self.print_seat(seat)
            print("                    ", end="")
            for seat in self.primeRight[i]:
                self.print_seat(seat)
            print()
        print()

        
        print("Classic Seats (INR 220)")
        for i in range(8):
            print(f"{i+9}\t\t\t", end="")
            for seat in self.classicLeft[i]:
                self.print_seat(seat)
            print("                    ", end="")
            for seat in self.classicRight[i]:
                self.print_seat(seat)
            print()

        print("\n")
        for j in range(5):
            print(" " * 72 + "|", end="")
            if j == 2:
                print("   YOUR EYES HERE   ", end="")
            else:
                print(" " * 20, end="")
            print("|")

    def book_tickets(self, count):
        for i in range(count):
            while True:
                print(f"\nTicket {i+1} of {count}")
                print("1. Recliner (500)")
                print("2. Prime (320)")
                print("3. Classic (220)")
                choice = int(input("Choose seat type: "))

                if choice == 1 and self.book_recliner():
                    break
                elif choice == 2 and self.book_prime():
                    break
                elif choice == 3 and self.book_classic():
                    break
                else:
                    print("Invalid choice. Try again.")

            if i != count - 1:
                self.display_seats()

    def book_recliner(self):
        col = input("Enter column (A-X): ").upper()
        if col < 'A' or col > 'X':
            print("Invalid column.")
            return False
        idx = ord(col) - ord('A')
        if self.recliner[idx]:
            print("Seat already booked.")
            return False
        self.recliner[idx] = True
        self.bill += 500
        return True

    def book_prime(self):
        row = int(input("Enter row (1-8): "))
        col = input("Enter column (A-J or O-X): ").upper()

        if not 1 <= row <= 8:
            print("Invalid row.")
            return False

        if 'A' <= col <= 'J':
            idx = ord(col) - ord('A')
            if self.primeLeft[row-1][idx]:
                print("Seat already booked.")
                return False
            self.primeLeft[row-1][idx] = True

        elif 'O' <= col <= 'X':
            idx = ord(col) - ord('O')
            if self.primeRight[row-1][idx]:
                print("Seat already booked.")
                return False
            self.primeRight[row-1][idx] = True
        else:
            print("Invalid column.")
            return False

        self.bill += 320
        return True

    def book_classic(self):
        row = int(input("Enter row (9-16): "))
        col = input("Enter column (A-J or O-X): ").upper()

        if not 9 <= row <= 16:
            print("Invalid row.")
            return False

        r = row - 9

        if 'A' <= col <= 'J':
            idx = ord(col) - ord('A')
            if self.classicLeft[r][idx]:
                print("Seat already booked.")
                return False
            self.classicLeft[r][idx] = True

        elif 'O' <= col <= 'X':
            idx = ord(col) - ord('O')
            if self.classicRight[r][idx]:
                print("Seat already booked.")
                return False
            self.classicRight[r][idx] = True
        else:
            print("Invalid column.")
            return False

        self.bill += 220
        return True

    def receipt(self):
        print(f"\nTotal Bill: Rs. {self.bill}")


def welcome():
    os.system("cls" if os.name == "nt" else "clear")
    print(f"Welcome to {RED}Tejendra's Cinema Hall{RESET}")
    input("Press Enter to continue...")


def select_hall():
    print("\nSelect Hall")
    print("1. Hall C1")
    print("2. Hall C2")
    print("3. Hall C3")
    print("4. Premium Hall")
    return int(input("Choice: "))


def main():
    welcome()

    halls = {
        1: Cinema(),
        2: Cinema(),
        3: Cinema(),
        4: Cinema()
    }

    hall_choice = select_hall()
    tickets = int(input("How many tickets? "))

    if hall_choice in halls:
        hall = halls[hall_choice]
        hall.display_seats()
        hall.book_tickets(tickets)
        hall.display_seats()
        hall.receipt()
    else:
        print("Invalid hall selection.")

    print("\nThank you for booking with Tejendra's Cinema Hall!")


if __name__ == "__main__":
    main()