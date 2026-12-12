# WEEK 08 - CAMPUS CAFE ORDER DESK #

AI Tool used: Cloud and ChatGPT

Prompt used: I asked cloud and chatgpt to help me find and fix errors in my code . I also asked how to make the menu, order and stock systems work correctly. I got help with understanding error messages, testing my code and correcting mistakes.

What did you change? : I fixed some errors in my code, especially in the file reading and saving parts. I also made sure that the menu loads correctly and the stock is updated after each order. Finally, I tested the program to check if all features work properly.

TEST:

====== CAMPUS CAFE ORDER DESK ========
1. Show menu
2. New order
3. Order history
4. Create report
5. Quit 
Choose an option: 1

 ---CAMPUS CAFE MENU---
 
C01  Latte          coffee    85.00 TRY  stock: 20

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 30

T02  Turkish Tea    tea       20.00 TRY  stock: 50

F01  Cheesecake     food     110.00 TRY  stock: 6

F02  Toast          food      90.00 TRY  stock: 10



====== CAMPUS CAFE ORDER DESK ========
1. Show menu
2. New order
3. Order history
4. Create report
5. Quit 
Choose an option: 2
Customer name: mehlika

 ---CAMPUS CAFE MENU---

C01  Latte          coffee    85.00 TRY  stock: 20

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 30

T02  Turkish Tea    tea       20.00 TRY  stock: 50

F01  Cheesecake     food     110.00 TRY  stock: 6

F02  Toast          food      90.00 TRY  stock: 10


Enter product code (or 'done' to finish): C01

Enter quantity: 1

Product added to order


 ---CAMPUS CAFE MENU---

C01  Latte          coffee    85.00 TRY  stock: 19

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 30

T02  Turkish Tea    tea       20.00 TRY  stock: 50

F01  Cheesecake     food     110.00 TRY  stock: 6

F02  Toast          food      90.00 TRY  stock: 10


Enter product code (or 'done' to finish): T01

Enter quantity: 2

Product added to order


 ---CAMPUS CAFE MENU---

C01  Latte          coffee    85.00 TRY  stock: 19

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 28

T02  Turkish Tea    tea       20.00 TRY  stock: 50

F01  Cheesecake     food     110.00 TRY  stock: 6

F02  Toast          food      90.00 TRY  stock: 10


Enter product code (or 'done' to finish): F01

Enter quantity: 2

Product added to order



---CAMPUS CAFE MENU---

C01  Latte          coffee    85.00 TRY  stock: 19

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 28

T02  Turkish Tea    tea       20.00 TRY  stock: 50

F01  Cheesecake     food     110.00 TRY  stock: 4

F02  Toast          food      90.00 TRY  stock: 10


Enter product code (or 'done' to finish): done


--- Order 1: mehlika ---

1 x Latte          85.00 TRY

2 x Green Tea      90.00 TRY

2 x Cheesecake     220.00 TRY

SUBTOTAL: 395.00 TRY

DİSCOUNT: 39.50 TRY

TOTAL: 355.50 TRY

Order saved succesfully



====== CAMPUS CAFE ORDER DESK ========

1. Show menu
2. New order
3. 3. Order history
4. Create report
5. Quit 
Choose an option: 3

---- ORDER HISTORY ----

Order ID: 1

Customer: mehlika

Products: {'C01': 1, 'T01': 2, 'F01': 2}

Total: 355.50 TRY

--------------------



====== CAMPUS CAFE ORDER DESK ========
1. Show menu
2. New order
3. Order history
4. Create report
5. Quit 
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
1. Show menu
2. New order
3. Order history
4. Create report
5. Quit 
Choose an option: 5
goodbye!


====== CAMPUS CAFE ORDER DESK ========
1. Show menu
2. New order
3. Order history
4. Create report
5. Quit 
Choose an option: 1

 ---CAMPUS CAFE MENU---

C01  Latte          coffee    85.00 TRY  stock: 19

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 28

T02  Turkish Tea    tea       20.00 TRY  stock: 50

F01  Cheesecake     food     110.00 TRY  stock: 4

F02  Toast          food      90.00 TRY  stock: 10



====== CAMPUS CAFE ORDER DESK ========

1. Show menu
2. New order
3. Order history
4. Create report
5. Quit 
Choose an option: 2
Customer name: ali

 ---CAMPUS CAFE MENU---

C01  Latte          coffee    85.00 TRY  stock: 19

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 28

T02  Turkish Tea    tea       20.00 TRY  stock: 50

F01  Cheesecake     food     110.00 TRY  stock: 4

F02  Toast          food      90.00 TRY  stock: 10



Enter product code (or 'done' to finish): F01

Enter quantity: 2

Product added to order


 ---CAMPUS CAFE MENU---

C01  Latte          coffee    85.00 TRY  stock: 19

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 28

T02  Turkish Tea    tea       20.00 TRY  stock: 50

F01  Cheesecake     food     110.00 TRY  stock: 2

F02  Toast          food      90.00 TRY  stock: 10



Enter product code (or 'done' to finish): T02

Enter quantity: 4

Product added to order



 ---CAMPUS CAFE MENU---

C01  Latte          coffee    85.00 TRY  stock: 19

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 28

T02  Turkish Tea    tea       20.00 TRY  stock: 46

F01  Cheesecake     food     110.00 TRY  stock: 2

F02  Toast          food      90.00 TRY  stock: 10



Enter product code (or 'done' to finish): c01

Enter quantity: 0

not enough stock or invalid quantity



 ---CAMPUS CAFE MENU---

C01  Latte          coffee    85.00 TRY  stock: 19

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 28

T02  Turkish Tea    tea       20.00 TRY  stock: 46

F01  Cheesecake     food     110.00 TRY  stock: 2

F02  Toast          food      90.00 TRY  stock: 10



Enter product code (or 'done' to finish): done



--- Order 2: ali ---

2 x Cheesecake     220.00 TRY

4 x Turkish Tea    80.00 TRY

SUBTOTAL: 300.00 TRY

DİSCOUNT: 30.00 TRY

TOTAL: 270.00 TRY

Order saved succesfully



====== CAMPUS CAFE ORDER DESK ========

1. Show menu
2. New order
3. Order history
4. Create report
5. Quit 
Choose an option: 2
Customer name: ayşe

 ---CAMPUS CAFE MENU---

C01  Latte          coffee    85.00 TRY  stock: 19

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 28

T02  Turkish Tea    tea       20.00 TRY  stock: 46

F01  Cheesecake     food     110.00 TRY  stock: 2

F02  Toast          food      90.00 TRY  stock: 10



Enter product code (or 'done' to finish): c01

Enter quantity: 20

not enough stock or invalid quantity



---CAMPUS CAFE MENU---

C01  Latte          coffee    85.00 TRY  stock: 19

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 28

T02  Turkish Tea    tea       20.00 TRY  stock: 46

F01  Cheesecake     food     110.00 TRY  stock: 2

F02  Toast          food      90.00 TRY  stock: 10



Enter product code (or 'done' to finish): c01

Enter quantity: 1

Product added to order



 ---CAMPUS CAFE MENU---

C01  Latte          coffee    85.00 TRY  stock: 18

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 28

T02  Turkish Tea    tea       20.00 TRY  stock: 46

F01  Cheesecake     food     110.00 TRY  stock: 2

F02  Toast          food      90.00 TRY  stock: 10



Enter product code (or 'done' to finish): f01

Enter quantity: 1

Product added to order



 ---CAMPUS CAFE MENU---

C01  Latte          coffee    85.00 TRY  stock: 18

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 28

T02  Turkish Tea    tea       20.00 TRY  stock: 46

F01  Cheesecake     food     110.00 TRY  stock: 1

F02  Toast          food      90.00 TRY  stock: 10



Enter product code (or 'done' to finish): f02

Enter quantity: 1

Product added to order



 ---CAMPUS CAFE MENU---

C01  Latte          coffee    85.00 TRY  stock: 18

C02  Americano      coffee    70.00 TRY  stock: 15

T01  Green Tea      tea       45.00 TRY  stock: 28

T02  Turkish Tea    tea       20.00 TRY  stock: 46

F01  Cheesecake     food     110.00 TRY  stock: 1

F02  Toast          food      90.00 TRY  stock: 9



Enter product code (or 'done' to finish): done



--- Order 3: ayşe ---

1 x Latte          85.00 TRY

1 x Cheesecake     110.00 TRY

1 x Toast          90.00 TRY

SUBTOTAL: 285.00 TRY

DİSCOUNT: 0.00 TRY

TOTAL: 285.00 TRY

Order saved succesfully



====== CAMPUS CAFE ORDER DESK ========
1. Show menu
2. New order
3. Order history
4. Create report
5. Quit 
Choose an option: 3

---- ORDER HISTORY ----

Order ID: 1

Customer: mehlika

Products: {'C01': 1, 'T01': 2, 'F01': 2}

Total: 355.50 TRY

--------------------

Order ID: 2

Customer: ali

Products: {'F01': 2, 'T02': 4}

Total: 270.00 TRY

--------------------

Order ID: 3

Customer: ayşe

Products: {'C01': 1, 'F01': 1, 'F02': 1}

Total: 285.00 TRY

--------------------



====== CAMPUS CAFE ORDER DESK ========

1. Show menu
2. New order
3. Order history
4. Create report
5. Quit 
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

1. Show menu
2. New order
3. Order history
4. Create report
5. Quit 
Choose an option: 5
goodbye!


Why Three Files?: I used three files to keep my code organized. The main.py file handles the menu and user choices, cafe.py contains the classes, and storage.py reads and saves data.



