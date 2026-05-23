class hotelfarecal:

    def __init__(self, rt=0, s=0, p=0, r=0, t=0,
                 a=1800, name='', address='',
                 cindate='', coutdate='', rno=101):

        print("\n\n***** WELCOME TO VILASH JI HOTEL *****\n")

        self.rt = rt
        self.r = r          # Restaurant bill
        self.t = t          # Laundry bill
        self.p = p          # Game bill
        self.s = s          # Room rent
        self.a = a          # Additional charges

        self.name = name
        self.address = address
        self.cindate = cindate
        self.coutdate = coutdate
        self.rno = rno

    # CUSTOMER DATA
    def inputdata(self):

        self.name = input("Enter Your Name: ")
        self.address = input("Enter Your Address: ")
        self.cindate = input("Enter Check-In Date: ")
        self.coutdate = input("Enter Check-Out Date: ")

        print("\nYour Room Number is:", self.rno)

    # ROOM RENT
    def roomrent(self):

        print("\nWe Have The Following Rooms For You:-")
        print("1. Type A ----> Rs 6000 PN")
        print("2. Type B ----> Rs 5000 PN")
        print("3. Type C ----> Rs 4000 PN")
        print("4. Type D ----> Rs 3000 PN")

        x = int(input("Enter Your Choice Please: "))
        n = int(input("For How Many Nights Did You Stay: "))

        if x == 1:
            print("You Have Opted Room Type A")
            self.s = 6000 * n

        elif x == 2:
            print("You Have Opted Room Type B")
            self.s = 5000 * n

        elif x == 3:
            print("You Have Opted Room Type C")
            self.s = 4000 * n

        elif x == 4:
            print("You Have Opted Room Type D")
            self.s = 3000 * n

        else:
            print("Please Choose A Valid Room")

        print("Your Room Rent Is =", self.s, "\n")

    # RESTAURANT BILL
    def restaurantbill(self):

        print("\n***** RESTAURANT MENU *****")

        print("""
1. Water      -----> Rs 20
2. Tea        -----> Rs 10
3. Breakfast  -----> Rs 90
4. Lunch      -----> Rs 110
5. Dinner     -----> Rs 150
6. Exit
""")

        while True:

            c = int(input("Enter Your Choice: "))

            if c == 1:
                d = int(input("Enter Quantity: "))
                self.r += 20 * d

            elif c == 2:
                d = int(input("Enter Quantity: "))
                self.r += 10 * d

            elif c == 3:
                d = int(input("Enter Quantity: "))
                self.r += 90 * d

            elif c == 4:
                d = int(input("Enter Quantity: "))
                self.r += 110 * d

            elif c == 5:
                d = int(input("Enter Quantity: "))
                self.r += 150 * d

            elif c == 6:
                break

            else:
                print("Invalid Option")

        print("Total Food Cost = Rs", self.r, "\n")

    # LAUNDRY BILL
    def laundrybill(self):

        print("\n******** LAUNDRY MENU ********")

        print("""
1. Shorts     -----> Rs 3
2. Trousers   -----> Rs 4
3. Shirt      -----> Rs 5
4. Jeans      -----> Rs 6
5. Girls Suit -----> Rs 8
6. Exit
""")

        while True:

            e = int(input("Enter Your Choice: "))

            if e == 1:
                f = int(input("Enter Quantity: "))
                self.t += 3 * f

            elif e == 2:
                f = int(input("Enter Quantity: "))
                self.t += 4 * f

            elif e == 3:
                f = int(input("Enter Quantity: "))
                self.t += 5 * f

            elif e == 4:
                f = int(input("Enter Quantity: "))
                self.t += 6 * f

            elif e == 5:
                f = int(input("Enter Quantity: "))
                self.t += 8 * f

            elif e == 6:
                break

            else:
                print("Invalid Option")

        print("Total Laundry Cost = Rs", self.t, "\n")

    # GAME BILL
    def gamebill(self):

        print("\n******** GAME MENU ********")

        print("""
1. Table Tennis -----> Rs 60
2. Bowling      -----> Rs 80
3. Snooker      -----> Rs 70
4. Video Games  -----> Rs 90
5. Pool         -----> Rs 50
6. Exit
""")

        while True:

            g = int(input("Enter Your Choice: "))

            if g == 1:
                h = int(input("Enter No Of Hours: "))
                self.p += 60 * h

            elif g == 2:
                h = int(input("Enter No Of Hours: "))
                self.p += 80 * h

            elif g == 3:
                h = int(input("Enter No Of Hours: "))
                self.p += 70 * h

            elif g == 4:
                h = int(input("Enter No Of Hours: "))
                self.p += 90 * h

            elif g == 5:
                h = int(input("Enter No Of Hours: "))
                self.p += 50 * h

            elif g == 6:
                break

            else:
                print("Invalid Option")

        print("Total Game Bill = Rs", self.p, "\n")

    # DISPLAY TOTAL BILL
    def display(self):

        print("\n******** HOTEL BILL ********")

        print("Customer Name:", self.name)
        print("Customer Address:", self.address)
        print("Check-In Date:", self.cindate)
        print("Check-Out Date:", self.coutdate)
        print("Room Number:", self.rno)

        print("\nRoom Rent:", self.s)
        print("Food Bill:", self.r)
        print("Laundry Bill:", self.t)
        print("Game Bill:", self.p)

        self.rt = self.s + self.r + self.t + self.p

        print("\nSub Total Bill:", self.rt)
        print("Additional Charges:", self.a)

        print("Grand Total Bill:", self.rt + self.a)

        self.rno += 1


# MAIN FUNCTION
def main():

    a = hotelfarecal()

    while True:

        print("""
1. Enter Customer Data
2. Calculate Room Rent
3. Calculate Restaurant Bill
4. Calculate Laundry Bill
5. Calculate Game Bill
6. Show Total Cost
7. Exit
""")

        b = int(input("Enter Your Choice: "))

        if b == 1:
            a.inputdata()

        elif b == 2:
            a.roomrent()

        elif b == 3:
            a.restaurantbill()

        elif b == 4:
            a.laundrybill()

        elif b == 5:
            a.gamebill()

        elif b == 6:
            a.display()

        elif b == 7:
            print("Thank You For Visiting!")
            break

        else:
            print("Invalid Choice")


# RUN PROGRAM
main()