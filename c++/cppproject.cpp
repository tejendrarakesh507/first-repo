#include <iostream>
#include <vector>
#include <array>
#include <cstdlib>
// #include <conio.h>

using namespace std;


const string RED = "\033[31m";
const string GREEN = "\033[32m";
const string RESET = "\033[0m";


class Cinema {
private:
    bool recliner[24] = {false};         // Recliner seats (single row)
    bool primeLeft[8][10] = {false};     // Prime seats on the left side
    bool primeRight[8][10] = {false};    // Prime seats on the right side
    bool classicLeft[8][10] = {false};   // Classic seats on the left side
    bool classicRight[8][10] = {false};  // Classic seats on the right side
    int bill = 0;
public:

    void displaySeats() {
        system("cls");

        // Print column headers (A-X)
        cout << endl << "\t\t\t";
        for (int i = 0; i < 24; i++) {
            cout << " " << static_cast<char>('A' + i) << "   ";
        }
        cout << endl << endl;

        // Print Recliner seats
        cout << "Recliner Seats: (INR. 500)" << endl << "0\t\t\t";
        for (bool seat : recliner) {
            if (seat)
                cout << RED << "[" << seat << "]" << RESET << "  ";
            else
                cout << GREEN << "[" << seat << "]" << RESET << "  ";
        }
        cout << endl << endl;

        // Print Prime seats
        cout << "Prime Seats: (INR. 320)" << endl;
        for (int i = 0; i < 8; i++) {
            cout << (i + 1) << "\t\t\t";
            
            // Left section
            for (bool seat : primeLeft[i]) {
                printSeat(seat);
            }
            
            // Middle aisle
            cout << "                    ";
            
            // Right section
            for (bool seat : primeRight[i]) {
                printSeat(seat);
            }
            cout << endl;
        }
        cout << endl;

        // Print Classic seats
        cout << "Classic Seats: (INR. 220)" << endl;
        for (int i = 0; i < 8; i++) {
            cout << (i + 9) << "\t\t\t";
            
            // Left section
            for (bool seat : classicLeft[i]) {
                printSeat(seat);
            }
            
            // Middle aisle
            cout << "                    ";
            
            // Right section
            for (bool seat : classicRight[i]) {
                printSeat(seat);
            }
            cout << endl;
        }
        cout << endl << endl;

        //Print Screen
        for(int j = 0;j<5;j++){
            for(int i = 0 ;i<72;i++){cout << " ";}
        cout << "|";
        if(j == 2){
            cout << "   YOUR EYES HERE   ";
        }
        else{
            for(int i = 0 ;i<20;i++){cout << " ";}
        }
        cout << "|" << endl;
        }
    }

    void bookTickets(int numTickets) {
        for (int i = 0; i < numTickets; i++) {
            int row, seatType;
            char column;
            
            // Display booking options
            displaySeatTypeMenu:            
            cout << "Which seat do you want? (Ticket " << (i + 1) << " of " << numTickets << ")" << endl
                 << "1. Recliner Seats (INR 500)" << endl
                 << "2. Prime Seats (INR 320)" << endl
                 << "3. Classic Seats (INR 220)" << endl;
                 
            cin >> seatType;
            
            switch (seatType) {
                case 1: // Recliner seats
                    if (!bookReclinerSeat(column)) {
                        goto displaySeatTypeMenu;
                    }
                    break;
                
                case 2: // Prime seats
                    if (!bookPrimeSeat(row, column)) {
                        goto displaySeatTypeMenu;
                    }
                    break;
    
                case 3: // Classic seats
                    if (!bookClassicSeat(row, column)) {
                        goto displaySeatTypeMenu;
                    }
                    break;
    
                default:
                    cout << "Please enter a valid choice (1-3)" << endl;
                    goto displaySeatTypeMenu;
            }
            
            // Display updated seating chart after each booking
            if (i < numTickets - 1) {
                displaySeats();
            }
        }
    }

    void reciept(){
        cout << "Your Total Bill is Rs. " <<bill << endl; 
    }

private:

    void printSeat(bool isBooked) {
        if (isBooked)
            cout << RED << "[" << isBooked << "]" << RESET << "  ";
        else
            cout << GREEN << "[" << isBooked << "]" << RESET << "  ";
    }

    bool bookReclinerSeat(char& column) {
        cout << "Enter Column (A-X): ";
        cin >> column;
        
        // Validate column
        if (column < 'A' || column >= 'A' + 24) {
            cout << "Invalid column. Please enter a column between A and X." << endl;
            return false;
        }
        
        // Check if seat is already booked
        if (recliner[column - 'A']) {
            cout << "Seat already booked. Please book another." << endl;
            return false;
        }
        
        // Book the seat
        recliner[column - 'A'] = true;
        bill+=500;
        return true;
    }

    bool bookPrimeSeat(int& row, char& column) {
        cout << "Enter row (1-8): ";
        cin >> row;
        cout << "Enter column (A-J or O-X): ";
        cin >> column;

        // Validate row
        if (row < 1 || row > 8) {
            cout << "Invalid row. Please enter a row between 1 and 8 for Prime seats." << endl;
            return false;
        }

        // Handle left side (columns A-J)
        if (column >= 'A' && column <= 'J') {
            if (primeLeft[row - 1][column - 'A']) {
                cout << "Seat already booked. Please book another." << endl;
                return false;
            }
            primeLeft[row - 1][column - 'A'] = true;
            bill+=320;
            return true;
        }
        // Handle right side (columns O-X)
        else if (column >= 'O' && column <= 'X') {
            if (primeRight[row - 1][column - 'O']) {
                cout << "Seat already booked. Please book another." << endl;
                return false;
            }
            primeRight[row - 1][column - 'O'] = true;
            bill+=320;
            return true;
        }
        else {
            cout << "Invalid column. Please enter a column between A-J or O-X." << endl;
            return false;
        }
    }

    bool bookClassicSeat(int& row, char& column) {
        cout << "Enter row (9-16): ";
        cin >> row;
        cout << "Enter column (A-J or O-X): ";
        cin >> column;

        // Validate row
        if (row < 9 || row > 16) {
            cout << "Invalid row. Please enter a row between 9 and 16 for Classic seats." << endl;
            return false;
        }

        // Adjust row index for classic seats array (rows 9-16 map to indices 0-7)
        int arrayRow = row - 9;

        // Handle left side (columns A-J)
        if (column >= 'A' && column <= 'J') {
            if (classicLeft[arrayRow][column - 'A']) {
                cout << "Seat already booked. Please book another." << endl;
                return false;
            }
            classicLeft[arrayRow][column - 'A'] = true;
            bill+=220;
            return true;
        }
        // Handle right side (columns O-X)
        else if (column >= 'O' && column <= 'X') {
            if (classicRight[arrayRow][column - 'O']) {
                cout << "Seat already booked. Please book another." << endl;
                return false;
            }
            classicRight[arrayRow][column - 'O'] = true;
            bill+=220;
            return true;
        }
        else {
            cout << "Invalid column. Please enter a column between A-J or O-X." << endl;
            return false;
        }
    }

};


void displayWelcomeScreen() {
    system("cls");
    cout << "Welcome to " << RED << "Hunar's Cinema Hall" << RESET << endl;
    cout << "Press Any Key To Continue...";
    cin.get();
    system("cls");
}

int getTicketCount() {
    int tickets;
    cout << "How many tickets do you want to book? ";
    cin >> tickets;
    return tickets;
}

int selectHall() {
    int choice;
    cout << "What hall would you like to book?" << endl
         << "1. Hall C1" << endl
         << "2. Hall C2" << endl
         << "3. Hall C3" << endl
         << "4. Premium Hall" << endl;
    cin >> choice;
    return choice;
}


int main() {

    displayWelcomeScreen();
    

    Cinema c1, c2, c3, premium;
    
    c1.displaySeats();
    

    int hallChoice = selectHall();
    

    int numTickets = getTicketCount();
    

    switch (hallChoice) {
        case 1:
            c1.displaySeats();        
            c1.bookTickets(numTickets);
            c1.displaySeats();
            c1.reciept();
            break;

        case 2:
            c2.displaySeats();
            c2.bookTickets(numTickets);
            c2.displaySeats();
            c2.reciept();
            break;

        case 3:
            c3.displaySeats();
            c3.bookTickets(numTickets);
            c3.displaySeats();
            c3.reciept();
            break;

        case 4:
            premium.displaySeats();
            premium.bookTickets(numTickets);
            premium.displaySeats();
            premium.reciept();
            break;

        default:
            cout << "Invalid hall selection. Please restart the program." << endl;
            break;
    }
    
    cout << "Thank you for booking with Hunar's Cinema Hall!" << endl;
    cout << "Press any key to exit...";
    cin.get();
    
    return 0;
}