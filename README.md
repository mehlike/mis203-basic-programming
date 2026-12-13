# Student Information 
**Name :** Mehlike Rana Şahin
**Student Number:** 2304109035
**Department:** Management Information Systems
**Course Name:** MIS203 - Basic Programming

...

### AI Assistance Details
**AI Tool Used:** Gemini
**Prompt Used:** "Write a simple python script that takes user input for name, age, and career goal, then prints them in a formatted student profile."
**What did you change?:** I added custom prompt text inside the 'input()' functions to make the terminal messages clear for the user.

# WEEK 02#
AI Tool Used: Gemini
How can I writw a python grade calculator with a while loop, continue for invalide socre, and break on quit?
What did you change: I used :.2f to show average score with just two decimal places.
What does break do in your program: It stops the infinite loop immediately when q is entered so the program can calculate and print the final stats.

# WEEK 03#
AI Tool Used: Gemini

Prompt Used: Create a Python program that calculates cinema ticket prices, including age and student discounts, using loops and conditional statements.

What did you cahnge: I used a `try-except` block to prevent the program from crashing if a user enters letters instead of numbers for the age input. I also applied the `.lower()` method to standardise string inputs like student status and day type regardless of letter case.
Tests:
1. Boundary Age Test (Under 6): 
   - Input: Name = `Ali`, Age = `5`, Day = `weekday`, Student = `no`  
   - Result: `Ali: 0.00 TRY (Free)`
2. Boundary Age Test (Age 12 limit for Child):  
   - Input: Name = `Ece`, Age = `12`, Day = `weekend`, Student = `yes`  
   - Result: `Ece: 150.00 TRY (Child)`
3. Student Discount Test:  
   - Input: Name = `Can`, Age = `22`, Day = `weekday`, Student = `yes`  
   - Result: `Can: 140.00 TRY (Student)`
   
Why does the order of the rules matter?
The order matters because Python evaluates conditions sequentially from top to bottom and only executes the first rule that matches. If the Student rule came before the Child rule, a 10-year-old student would trigger the Student rule first and receive a 30% discount instead of the 40% Child discount they are entitled to.

# WEEK 04#

AI Tool used: Gemini

Prompt Used: Asked the AI to add error handling('try-except'), range limits (1-100)

What did you change?: Added crash protection for text inputs, blocked numbers outside 1-100 without losing attempts, and styled the square root hint.

Tests:
WELCOME TO THE NUMBER GUESSING GAME!
I picked a number between 1 and 100. You have 7 attemps.!

What is your guess? (Remaining attempts: 7) 105
Invalid number! please enter a number between 1 and 100.
What is your guess? (Remaining attempts: 7) 100
Guess a LOWER number!
What is your guess? (Remaining attempts: 6) 90
Guess a LOWER number!
What is your guess? (Remaining attempts: 5) 80
Guess a LOWER number!
What is your guess? (Remaining attempts: 4) 40
Guess a LOWER number!
What is your guess? (Remaining attempts: 3) 10
Guess a LOWER number!

 HINT: The square root of the secret number is about 1.73!
What is your guess? (Remaining attempts: 2) 3
CONGRATULATIONS! You guessed the number 3 correctly!

Why does the order of the rules matter?: Error and range checks must run first to prevent crashes and invalid inputs before any guess is evaluated or attempts are reduced.


# WEEK 08 #- CAMPUS CAFE ORDER DESK
AI Tool used: Cloud and ChatGPT

Prompt used: I asked cloud and chatgpt to help me find and fix errors in my code . I also asked how to make the menu, order and stock systems work correctly. I got help with understanding error messages, testing my code and correcting mistakes.

What did you change? : I fixed some errors in my code, especially in the file reading and saving parts. I also made sure that the menu loads correctly and the stock is updated after each order. Finally, I tested the program to check if all features work properly.

TEST:

====== CAMPUS CAFE ORDER DESK ========


1.Show menu

2.New order

3.Order history

4.Create report

5.Quit

Choose an option: 1


---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 20

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 30

T02 Turkish Tea tea 20.00 TRY stock: 50

F01 Cheesecake food 110.00 TRY stock: 6

F02 Toast food 90.00 TRY stock: 10

====== CAMPUS CAFE ORDER DESK ========

1.Show menu

2.New order

3.Order history

4.Create report

5.Quit

Choose an option: 2 

Customer name: mehlika


---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 20

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 30

T02 Turkish Tea tea 20.00 TRY stock: 50

F01 Cheesecake food 110.00 TRY stock: 6

F02 Toast food 90.00 TRY stock: 10

Enter product code (or 'done' to finish): C01

Enter quantity: 1

Product added to order

---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 19

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 30

T02 Turkish Tea tea 20.00 TRY stock: 50

F01 Cheesecake food 110.00 TRY stock: 6

F02 Toast food 90.00 TRY stock: 10

Enter product code (or 'done' to finish): T01

Enter quantity: 2

Product added to order

---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 19

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 28

T02 Turkish Tea tea 20.00 TRY stock: 50

F01 Cheesecake food 110.00 TRY stock: 6

F02 Toast food 90.00 TRY stock: 10

Enter product code (or 'done' to finish): F01

Enter quantity: 2

Product added to order

---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 19

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 28

T02 Turkish Tea tea 20.00 TRY stock: 50

F01 Cheesecake food 110.00 TRY stock: 4

F02 Toast food 90.00 TRY stock: 10

Enter product code (or 'done' to finish): done

--- Order 1: mehlika ---

1 x Latte 85.00 TRY

2 x Green Tea 90.00 TRY

2 x Cheesecake 220.00 TRY

SUBTOTAL: 395.00 TRY

DİSCOUNT: 39.50 TRY

TOTAL: 355.50 TRY

Order saved succesfully

====== CAMPUS CAFE ORDER DESK ========

1.Show menu

2.New order

3.Order history

4.Create report

5.Quit

Choose an option: 3


---- ORDER HISTORY ----

Order ID: 1

Customer: mehlika

Products: {'C01': 1, 'T01': 2, 'F01': 2}

Total: 355.50 TRY

====== CAMPUS CAFE ORDER DESK ========


1.Show menu

2.New order

3.Order history

4.Create report

5.Quit

Choose an option: 4


--- CAMPUS CAFE REPORT ---

Total orders: 1

Total revenue: 355.50 TRY

Average order value: 355.50 TRY

Best selling product: Green Tea

--- CATEGORY SALES ---

coffee: 1

tea: 2

food: 2

--- LOW STOCK PRODUCTS ---

Cheesecake: 4 left

Report saved to report.txt.

====== CAMPUS CAFE ORDER DESK ========

1.Show menu

2.New order

3.Order history

4.Create report

5.Quit 

Choose an option: 5 

goodbye!


====== CAMPUS CAFE ORDER DESK ========

1.Show menu

2.New order

3.Order history

4.Create report

5.Quit

Choose an option: 1


---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 19

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 28

T02 Turkish Tea tea 20.00 TRY stock: 50

F01 Cheesecake food 110.00 TRY stock: 4

F02 Toast food 90.00 TRY stock: 10

====== CAMPUS CAFE ORDER DESK ========

1.Show menu

2.New order

3.Order history

4.Create report

5.Quit 

Choose an option: 2

Customer name: ali


---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 19

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 28

T02 Turkish Tea tea 20.00 TRY stock: 50

F01 Cheesecake food 110.00 TRY stock: 4

F02 Toast food 90.00 TRY stock: 10

Enter product code (or 'done' to finish): F01

Enter quantity: 2

Product added to order

---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 19

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 28

T02 Turkish Tea tea 20.00 TRY stock: 50

F01 Cheesecake food 110.00 TRY stock: 2

F02 Toast food 90.00 TRY stock: 10

Enter product code (or 'done' to finish): T02

Enter quantity: 4

Product added to order

---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 19

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 28

T02 Turkish Tea tea 20.00 TRY stock: 46

F01 Cheesecake food 110.00 TRY stock: 2

F02 Toast food 90.00 TRY stock: 10

Enter product code (or 'done' to finish): c01

Enter quantity: 0

not enough stock or invalid quantity

---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 19

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 28

T02 Turkish Tea tea 20.00 TRY stock: 46

F01 Cheesecake food 110.00 TRY stock: 2

F02 Toast food 90.00 TRY stock: 10

Enter product code (or 'done' to finish): done

--- Order 2: ali ---

2 x Cheesecake 220.00 TRY

4 x Turkish Tea 80.00 TRY

SUBTOTAL: 300.00 TRY

DİSCOUNT: 30.00 TRY

TOTAL: 270.00 TRY

Order saved succesfully

====== CAMPUS CAFE ORDER DESK ========

1.Show menu

2.New order

3.Order history

4.Create report

5.Quit

Choose an option: 2 

Customer name: ayşe


---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 19

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 28

T02 Turkish Tea tea 20.00 TRY stock: 46

F01 Cheesecake food 110.00 TRY stock: 2

F02 Toast food 90.00 TRY stock: 10

Enter product code (or 'done' to finish): c01

Enter quantity: 20

not enough stock or invalid quantity

---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 19

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 28

T02 Turkish Tea tea 20.00 TRY stock: 46

F01 Cheesecake food 110.00 TRY stock: 2

F02 Toast food 90.00 TRY stock: 10

Enter product code (or 'done' to finish): c01

Enter quantity: 1

Product added to order

---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 18

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 28

T02 Turkish Tea tea 20.00 TRY stock: 46

F01 Cheesecake food 110.00 TRY stock: 2

F02 Toast food 90.00 TRY stock: 10

Enter product code (or 'done' to finish): f01

Enter quantity: 1

Product added to order

---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 18

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 28

T02 Turkish Tea tea 20.00 TRY stock: 46

F01 Cheesecake food 110.00 TRY stock: 1

F02 Toast food 90.00 TRY stock: 10

Enter product code (or 'done' to finish): f02

Enter quantity: 1

Product added to order

---CAMPUS CAFE MENU---

C01 Latte coffee 85.00 TRY stock: 18

C02 Americano coffee 70.00 TRY stock: 15

T01 Green Tea tea 45.00 TRY stock: 28

T02 Turkish Tea tea 20.00 TRY stock: 46

F01 Cheesecake food 110.00 TRY stock: 1

F02 Toast food 90.00 TRY stock: 9

Enter product code (or 'done' to finish): done

--- Order 3: ayşe ---

1 x Latte 85.00 TRY

1 x Cheesecake 110.00 TRY

1 x Toast 90.00 TRY

SUBTOTAL: 285.00 TRY

DİSCOUNT: 0.00 TRY

TOTAL: 285.00 TRY

Order saved succesfully

====== CAMPUS CAFE ORDER DESK ========

1.Show menu

2.New order

3.Order history

4.Create report

5.Quit 

Choose an option: 3


---- ORDER HISTORY ----

Order ID: 1

Customer: mehlika

Products: {'C01': 1, 'T01': 2, 'F01': 2}

Total: 355.50 TRY

Order ID: 2

Customer: ali

Products: {'F01': 2, 'T02': 4}

Total: 270.00 TRY

Order ID: 3

Customer: ayşe

Products: {'C01': 1, 'F01': 1, 'F02': 1}

Total: 285.00 TRY

====== CAMPUS CAFE ORDER DESK ========

1.Show menu

2.New order

3.Order history

4.Create report

5.Quit

Choose an option: 4


--- CAMPUS CAFE REPORT ---

Total orders: 3

Total revenue: 910.50 TRY

Average order value: 303.50 TRY

Best selling product: Cheesecake

--- CATEGORY SALES ---

coffee: 2

tea: 6

food: 6

--- LOW STOCK PRODUCTS ---

Cheesecake: 1 left

Report saved to report.txt.

====== CAMPUS CAFE ORDER DESK ========

1.Show menu

2.New order

3.Order history

4.Create report

5.Quit

Choose an option: 5 

goodbye!

Why Three Files?: I used three files to keep my code organized. The main.py file handles the menu and user choices, cafe.py contains the classes, and storage.py reads and saves data.

