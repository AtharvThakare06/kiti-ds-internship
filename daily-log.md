# KUMARINFOTECH
DATA SCIENCE INTERNSHIP PROGRAMME

# Day 1 of the Data Science Internship Programme at Kumar IT Training Institute (KITI).
1. Install Anaconda (Python 3.12 or newer) and verify the installation using:
   python --version

2. Launch JupyterLab and ensure it is working properly.

3. Install VS Code along with the Python and Jupyter extensions. Configure the Anaconda interpreter.

4. Install Git and configure your Git username and email.

5. Create a professional GitHub account (if you don't already have one).

6. Create a PUBLIC GitHub repository named:
   kiti-ds-internship

7. Create the following folder structure:

   kiti-ds-internship/
   ├── README.md
   ├── daily-log.md
   ├── notes/
   └── month-1/
       └── week-1/
           └── day-01/

8. Create a Jupyter Notebook named hello_data_science.ipynb containing:
   - A brief introduction about yourself.
   - Python version using sys.version.
   - Calculate the total internship duration (12 weeks × 6 days).
   - List three things you want to learn during this internship.

9. Update README.md with your name, programme details, installed tools and learning goals.

10. Create notes/ds-lifecycle.md explaining the CRISP-DM Data Science Lifecycle in your own words (150–200 words), using a real-world business example.

11. Take a screenshot named setup.png showing JupyterLab running and Python version output. Save it inside day-01/.

12. Push all your work to GitHub with a meaningful commit message:
    day-01: setup, README and first notebook

# Day 2 of the Data Science Internship Programme at Kumar IT Training Institute (KITI).
1. Introduction Card
   - Store your name, age, college, city and favourite subject in variables.
   - Print a neatly formatted introduction card using f-strings.

2. Temperature Converter
   - Convert 37°C to Fahrenheit.
   - Convert 98.6°F to Celsius.
   - Write both conversion formulas in Markdown.

3. BMI Calculator
   - Take weight (kg) and height (cm) as user inputs.
   - Convert input values into appropriate data types.
   - Calculate and display BMI rounded to one decimal place.

4. Interest Calculator
   - Calculate Simple Interest and Compound Interest.
   - Principal: ₹50,000
   - Rate: 7.5% per annum
   - Time: 3 years
   - Calculate the difference between both interests.

5. Time Conversion
   - Convert 98,765 seconds into HH:MM:SS format.
   - Use only // and % operators.

6. String Cleaning
   - Start with the string:
     " kumar it training institute, KALYAN "
   - Remove extra spaces.
   - Convert it into title case.
   - Count the letter 'i' (case-insensitive).
   - Replace the comma with a hyphen.
   - Split the string into a list of words.

7. String Slicing
   - Print the first three and last three characters of a word.
   - Reverse the word using slicing.
   - Check whether the word is a palindrome.
   - Test with "level" and "python".

8. Type-Casting Puzzles
   Predict and execute the following expressions:
   - "10" + "20"
   - int("10") + int("20")
   - float("3.5") * 2
   - int(3.99)
   - round(2.5)
   - round(3.5)
   - bool("")
   - bool("0")
   Explain the unexpected results in Markdown. Research Python's Banker's Rounding.

9. GST Invoice Generator
   - Create an invoice for three products.
   - Store product name, unit price and quantity.
   - Calculate individual totals, subtotal, 18% GST and grand total.
   - Display a properly formatted invoice.

10. Stipend Eligibility Checker
    An intern is eligible if:
    - Attendance is at least 85%.
    - AND (score is at least 70 OR project rank is 3 or below).

    Write the Boolean expression and test it with four different input combinations.

# Day 3 of the Data Science Internship Programme at Kumar IT Training Institute (KITI).

1. Grade Calculator
   - Accept marks between 0 and 100.
   - Assign grades based on the following criteria:
     A+ : 90 and above
     A  : 75–89
     B  : 60–74
     C  : 45–59
     D  : 35–44
     Fail: Below 35
   - Reject invalid marks outside the 0–100 range.

2. BMI Category
   - Extend yesterday's BMI calculator.
   - Display the BMI category:
     Underweight: Below 18.5
     Normal: 18.5–24.9
     Overweight: 25–29.9
     Obese: 30 and above.

3. Data–Science
   - Print numbers from 1 to 50.
   - For multiples of 3, print "Data".
   - For multiples of 5, print "Science".
   - For multiples of both, print "DataScience".
   - Print the number otherwise.

4. Multiplication Table
   - Accept a number from the user.
   - Print its multiplication table up to 12.
   - Use properly aligned output.

5. Prime Numbers
   - Print all prime numbers between 1 and 100.
   - Display the total count of prime numbers.
   - Use break to stop checking a number once a divisor is found.
   - Expected prime count: 25.

6. Digit Operations
   - Accept a number from the user.
   - Using a while loop, calculate the sum of its digits.
   - Also display the reverse of the number.
   - Example: Input: 12345
     Digit Sum: 15
     Reverse: 54321

7. Number Guessing Game
   - Generate a random number between 1 and 100 using random.randint().
   - Give the user a maximum of 7 attempts.
   - Display "Too High" or "Too Low" hints.
   - Display the number of attempts used.

8. Star Pattern
   - Print a centred star pyramid.
   - Accept the pyramid height from the user.
   - Test with height = 5.

9. Electricity Bill Calculator
   Calculate electricity charges using the following slabs:
   - First 100 units: ₹3 per unit.
   - Units 101–300: ₹5 per unit.
   - Above 300 units: ₹7.50 per unit.
   - Fixed charge: ₹50.

   Calculate bills for:
   - 75 units
   - 250 units
   - 420 units

   Display the slab-wise breakdown.

10. ATM Simulator
    Create a menu-driven ATM application using while True.

    Menu:
    1. Check Balance
    2. Deposit
    3. Withdraw
    4. Exit

    Requirements:
    - Initial balance: ₹10,000.
    - Allow deposits and withdrawals.
    - Reject negative amounts.
    - Prevent withdrawals exceeding the available balance.
    - Continue displaying the menu until the user selects Exit.

# Day 4 of the Data Science Internship Programme at Kumar IT Training Institute (KITI).

1. List Basics
   - Use the following list:
     [42, 7, 19, 88, 7, 63, 25, 91, 7, 50]
   - Find minimum, maximum, sum and average using loops (do not use min(), max() or sum()).
   - Verify the results using Python built-in functions.
   - Sort the list in ascending and descending order.
   - Count how many times 7 appears.

2. Remove Duplicates
   - Remove duplicate elements from the same list while maintaining the original order.
   - Explain why list(set(x)) does not guarantee the original order.

3. Word Frequency Counter
   - Create a paragraph containing approximately 80 words.
   - Convert all words to lowercase and remove punctuation.
   - Count the frequency of each word.
   - Display the five most frequently occurring words.

4. Skill Sets
   Consider two batches with the following skills:

   Batch A: python, excel, sql, tableau
   Batch B: python, power bi, sql, statistics

   Find:
   - Common skills between both batches.
   - Skills unique to Batch A.
   - Skills unique to Batch B.
   - All combined skills without duplicates.

5. Tuples
   - Store five cities as tuples containing:
     (city_name, latitude, longitude)
   - Unpack the tuples using a loop.
   - Display each city's information.
   - Explain why tuples are suitable for storing coordinates.

6. Student Analytics
   Create a list of 8 students.

   Each student must have:
   - Name
   - City
   - Marks in five subjects: Python, Statistics, SQL, Excel and Communication.

   Perform the following analysis:
   - Calculate each student's total marks and percentage.
   - Identify the class topper.
   - Calculate subject-wise averages.
   - Identify students scoring below 40 in any subject.
   - Count the number of students from each city.

7. Dictionary Inversion
   Convert the following dictionary:

   {"Aarav": "Kalyan", "Diya": "Thane", "Kabir": "Kalyan"}

   Into:

   {"Kalyan": ["Aarav", "Kabir"], "Thane": ["Diya"]}

   The solution should also work when multiple students belong to the same city.

8. Inventory Management System
   Create a product dictionary with at least 6 products.

   Each product should contain:
   - Product name
   - Price
   - Available quantity

   Implement:
   - Sell products by reducing stock quantity.
   - Prevent selling more than the available quantity.
   - Restock products.
   - Calculate the total inventory stock value.
   - Display products having a quantity below 20.

9. Matrix Transpose
   - Create a 3 × 4 matrix using nested lists.
   - Transpose the matrix using loops.
   - Perform the same operation using zip(*matrix).
   - Display and compare both results.

10. Real-World Data Structure Reflection

    In a Markdown cell, provide one real-world data example for each:
    - List
    - Tuple
    - Set
    - Dictionary

    Explain why that particular data structure is suitable for the example.

# Day 5 KITI client List & List of what i know and learn .

1. Make a list what i know and learned
   - Programming
   - Data Science
   - Data Collection
   - Tools
   - On Training & Internships
3. KITI client List
   - write a code to store and print Name of Client, Work of Client, Amount
  
# Day 6 of the Data Science Internship Programme at Kumar IT Training Institute (KITI).

Today's Task: DS-M1-T06 – Week 1 Practical Assignment & Student Report Card Generator

Today, you will apply your Python knowledge from the first four completed assignments and build a practical command-line application.

There will be no mentor session or live review today. Complete the assignment independently and submit your GitHub repository for evaluation later.

PART A: MINI PROJECT (STUDENT REPORT CARD GENERATOR)

Project Title: Student Report Card Generator

Create a menu-driven Python application to manage student academic records.

PROJECT REQUIREMENTS:

1. Student Data Management
   - Store at least 10 student records.
   - Each student must have:
     - Student Name
     - Roll Number
     - Marks in five subjects
   - Use a list of dictionaries to store student records.

2. Application Menu

   Create the following menu:

   1. Add New Student
   2. Show Student Report Card
   3. Show Class Summary
   4. Search Student by Name
   5. Show Class Ranking
   6. Exit

3. Add New Student
   - Accept student details and marks.
   - Ensure roll numbers are unique.
   - Validate marks between 0 and 100.
   - Reject invalid inputs.

4. Student Report Card
   - Display marks in all five subjects.
   - Calculate individual subject grades.
   - Display Pass/Fail status for each subject.
   - Passing marks: 35.
   - Calculate total marks and percentage.
   - Display overall grade and result.
   - If a student fails in any subject, the overall result must be FAIL.

5. Class Summary

   Display:
   - Total number of students.
   - Class average percentage.
   - Class topper.
   - Subject-wise average marks.
   - Highest score in each subject.
   - Overall pass percentage.
   - Grade distribution.

6. Student Search
   - Search students using their names.
   - Support partial name matching.
   - Search must be case-insensitive.
   - Display all matching records.

7. Class Ranking
   - Rank students according to their total marks.
   - Display rank, name, roll number and total marks.
   - Display the highest-scoring student first.

8. Code Organisation
   - Organise the application into reusable functions.
   - Use functions for calculations and grade assignment.
   - Avoid repeating the same logic.
   - Include a main() function.
   - Use the if __name__ == "__main__": entry point.

PART B: WEEK 1 WEEKLY REFLECTION

Create a Markdown file named:

month-1/week-1/weekly-reflection.md

Answer the following questions in your own words:

1. Learning Summary
   - What did you learn during Week 1?
   - Which Python concepts did you understand best?

2. Technical Understanding
   - Explain the difference between lists, tuples, sets and dictionaries.
   - What is the difference between a function and a module?
   - Why are functions important in programming?

3. Challenges
   - Which assignment or exercise was the most difficult?
   - What technical problems did you face?
   - How did you solve those problems?

4. Practical Experience
   - Which task helped you improve your programming logic the most?
   - What did you learn while building the Student Report Card Generator?

5. Self-Evaluation
   - Rate your Python confidence from 1 to 10.
   - What are your current weaknesses?
   - What would you like to improve in the next week?

# Day 07 - FILE HANDLING & EXCEPTIONS
Task ID: DS-M1-T07
Estimated Time: 6 Hours
Submission Deadline: 6:00 PM

OBJECTIVE:
Learn how to read, write, and process text, CSV, and JSON files in Python. Practise handling invalid data and exceptions so your programs do not crash when unexpected input is encountered.

--------------------------------------------------
PART 1: CONCEPT LEARNING
--------------------------------------------------

Study the following Python concepts:

1. File handling:
   - open()
   - Reading files using "r"
   - Writing files using "w"
   - Appending using "a"
   - Using the with statement
   - UTF-8 encoding

2. CSV handling:
   - Importing the csv module
   - csv.reader()
   - csv.DictReader()
   - csv.writer()
   - csv.DictWriter()

3. JSON handling:
   - Importing the json module
   - json.load()
   - json.dump()
   - Working with Python dictionaries and lists

4. Exception handling:
   - try and except
   - else and finally
   - ValueError
   - FileNotFoundError
   - KeyError
   - ZeroDivisionError

Do not just copy examples. Run them and understand their output.

--------------------------------------------------
PART 2: PRACTICAL ASSIGNMENT
--------------------------------------------------

PROJECT: SALES DATA CLEANING SYSTEM

Create a CSV file named sales_raw.csv containing approximately 200 sales records.

Your dataset must have these columns:

- order_id
- date
- product
- category
- quantity
- unit_price
- city

Include some intentionally incorrect records:
- Blank quantities
- Text values in numeric fields
- Negative prices
- Missing values
- Incorrect or incomplete records

You can create the dataset manually or write a Python script to generate it.

Now complete the following tasks:

TASK 1: READ CSV DATA
- Read sales_raw.csv using csv.DictReader.
- Display the first five records.
- Display the total number of records.

TASK 2: VALIDATE AND CALCULATE REVENUE
- Calculate revenue using quantity × unit_price.
- Skip invalid records using try/except.
- Maintain a list of rejected records.
- Record each rejected row number and its rejection reason.

TASK 3: GENERATE CLEAN FILES
Create the following files:

1. sales_clean.csv
   - Store all valid records.

2. sales_rejected.csv
   - Store all invalid records.
   - Include an additional column named "reason".

TASK 4: GENERATE JSON SUMMARY
Calculate:
- Total revenue by category.
- Total revenue by city.

Save both summaries in summary.json using json.dump() with indent=2.

TASK 5: CREATE A SAFE DIVISION FUNCTION

Write a function:

safe_divide(a, b)

Requirements:
- Return the result of a / b when the denominator is not zero.
- Return None when the denominator is zero.
- Log a warning when division by zero occurs.

Use this function to calculate the average order value for each city.

TASK 6: HANDLE MISSING FILES
- Handle FileNotFoundError.
- If sales_raw.csv does not exist, display a helpful message.
- Do not display a Python stack trace to the user.

TASK 7: CREATE A RUN LOG
Every time your program executes, append a timestamped entry to run_log.txt.

Use:
datetime.now()

TASK 8: CREATE A REUSABLE SCRIPT
Convert your complete solution into:

clean_sales.py

The script must execute from the terminal using:

python clean_sales.py

Use functions to organise your code properly.

--------------------------------------------------
PART 3: JUPYTER NOTEBOOK
--------------------------------------------------

Create file_handling.ipynb.

Demonstrate the following separately:

1. Creating and reading a text file.
2. Appending content to a text file.
3. Reading a CSV file.
4. Writing a CSV file.
5. Reading and writing JSON.
6. Handling FileNotFoundError.
7. Handling ValueError.
8. Handling division by zero.

Include short explanations and outputs for each exercise.

--------------------------------------------------
PART 4: GITHUB SUBMISSION
--------------------------------------------------

Maintain the following folder structure:

kiti-ds-internship/
│
├── README.md
├── daily-log.md
│
└── month-1/
    └── week-2/
        └── day-01/
            ├── clean_sales.py
            ├── file_handling.ipynb
            ├── sales_raw.csv
            ├── sales_clean.csv
            ├── sales_rejected.csv
            ├── summary.json
            └── run_log.txt

Update your README.md and daily-log.md with your work.

# day 8 - Comprehensions, Modules & Object-Oriented Programming (OOP)

Today's objective is to write cleaner Python code using comprehensions, organise code into reusable modules, understand virtual environments and implement object-oriented programming concepts.

Complete the following tasks:

PART A: PYTHON COMPREHENSIONS

1. List Comprehension
   - Generate squares of all even numbers between 1 and 30.
   - Generate cubes of numbers from 1 to 10.
   - Extract all numbers divisible by 5 from a list of 1–100.
   - Create a list of numbers that are greater than 50 and divisible by 3.

2. Set Comprehension
   - Create a list of 10 email addresses belonging to different domains.
   - Extract unique email domains using set comprehension.
   - Display the total number of unique domains.

3. Dictionary Comprehension
   - Create a dictionary containing words and their lengths.
   - Include only words having more than four characters.
   - Create a dictionary of numbers and their squares from 1 to 15.
   - Create a dictionary containing student names and their marks.

4. Nested List Comprehension
   Given:
   [[1, 2], [3, 4, 5], [6]]

   - Flatten the nested list into a single list.
   - Create a new list containing only even numbers.
   - Explain how nested list comprehensions work.

5. Loop to Comprehension Conversion
   - Select three loops from your previous assignments.
   - Rewrite them using list, set or dictionary comprehensions.
   - Compare readability between both approaches.

PART B: VIRTUAL ENVIRONMENTS & MODULES

6. Virtual Environment Setup

   Create a dedicated virtual environment for your internship project.

   Commands:

   python -m venv .venv

   Activate the environment according to your operating system.

   Install the following packages:

   pip install numpy pandas

   Generate a requirements.txt file:

   pip freeze > requirements.txt

   Verify that the installed packages are listed correctly.

7. Python Modules

   - Create a Python module named utility.py.
   - Add at least five reusable functions.
   - Import these functions into another Python script.
   - Demonstrate how Python imports and executes modules.
   - Explain the purpose of __name__ == "__main__".

PART C: OBJECT-ORIENTED PROGRAMMING

8. Bank Account Class

   Create a file named bank.py.

   Implement a BankAccount class with:

   Attributes:
   - owner
   - balance
   - transaction history

   Methods:
   - deposit(amount)
   - withdraw(amount)
   - statement()
   - __repr__()

   Requirements:
   - Reject negative deposits.
   - Prevent withdrawals exceeding the available balance.
   - Maintain transaction history.
   - Display account information properly.

9. Savings Account Using Inheritance

   Create a SavingsAccount class that inherits from BankAccount.

   Additional requirements:
   - Add an add_interest() method.
   - Set an annual interest rate of 3.5%.
   - Allow a maximum of three withdrawals per month.
   - Reset the withdrawal counter when a new month begins.
   - Prevent withdrawals when the monthly limit is reached.

10. Student Class

    Create a Student class with:

    Attributes:
    - name
    - roll_number
    - marks (dictionary containing five subjects)

    Methods:
    - total()
    - percentage()
    - grade()
    - is_pass()

    Requirements:
    - Calculate total marks and percentage.
    - Assign grades using your previously created grade() function.
    - Determine whether the student has passed all subjects.
    - Create at least five student objects.
    - Sort students by percentage using sorted() and key.

PART D: PRODUCT & SHOPPING CART SYSTEM

11. Create Product and Cart Classes.

    Product class:
    - Product ID
    - Product name
    - Price
    - Available stock

    Cart class:
    - Store products and quantities.
    - add()
    - remove()
    - subtotal()
    - checkout(gst=0.18, coupon=None)

    Requirements:
    - Add multiple products to the cart.
    - Prevent adding unavailable quantities.
    - Remove products from the cart.
    - Calculate subtotal.
    - Apply 18% GST.
    - Implement coupon code KITI10 for 10% discount.
    - Maximum coupon discount should be ₹200.
    - Display a final checkout invoice.

PART E: CONCEPTUAL UNDERSTANDING

12. Create a Markdown section in your notebook explaining:

    - What is Object-Oriented Programming?
    - What are classes and objects?
    - What is self in Python?
    - Why is __init__ used?
    - Difference between instance attributes and class attributes.
    - What is inheritance?
    - Difference between normal loops and comprehensions.
    - Why are virtual environments important?

Write explanations in your own words with practical examples.

# Day 09 - DS-M1-T09 – NumPy I: Arrays, Indexing & Vectorisation

Today's objective is to learn how to create and manipulate NumPy arrays, perform indexing and slicing, understand views and copies, and explore why vectorised operations are significantly faster than normal Python loops.

Please complete the following tasks:

PART A: NUMPY ARRAY CREATION

1. Create NumPy Arrays

   Import NumPy:

   import numpy as np

   Create the following arrays:

   - A 1-D array containing numbers from 1 to 20.
   - A 4×5 array filled with zeros.
   - A 3×3 identity matrix.
   - An array containing 10 evenly spaced numbers between 0 and 1.
   - A 5×4 array of random integers between 1 and 100.

   For random numbers, use:

   rng = np.random.default_rng(42)

   For every array, display:

   - shape
   - ndim
   - dtype
   - size

   Understand what each of these properties represents.

PART B: INDEXING & SLICING

2. NumPy Array Indexing

   Create a 6×6 array containing numbers from 1 to 36.

   Extract and display:

   - The third row.
   - The last column.
   - The central 2×2 block.
   - Every alternate row.
   - All four corner elements.
   - All elements divisible by 4.

   Use NumPy indexing, slicing and boolean masking.

   Explain how each operation works.

PART C: RESHAPING & ARRAY MANIPULATION

3. Reshaping Arrays

   Create small NumPy arrays and demonstrate the following operations:

   - reshape()
   - flatten()
   - ravel()
   - transpose()
   - np.concatenate()
   - np.vstack()
   - np.hstack()
   - np.split()

   Requirements:

   - Demonstrate each operation with an example.
   - Display the original and resulting arrays.
   - Write one or two lines explaining what each operation does.
   - Identify which operations return a view or a copy where applicable.

PART D: VIEWS & COPIES

4. Understanding Views and Copies

   Create a NumPy array and extract a slice from it.

   Perform the following:

   - Modify an element in the sliced array.
   - Display the original array after modification.
   - Observe whether the original array changes.
   - Create another slice using .copy().
   - Modify the copied array.
   - Verify that the original array remains unchanged.

   Explain the difference between a view and a copy.

PART E: PERFORMANCE & VECTORIZATION

5. Python Loop vs List Comprehension vs NumPy

   Create an array containing 1,000,000 random numbers.

   Calculate the square of every number using three approaches:

   A. Normal Python Loop
      - Use a for loop.
      - Store the squared values in a Python list.

   B. List Comprehension
      - Perform the same operation using list comprehension.

   C. NumPy Vectorization
      - Perform the same operation using NumPy array multiplication.

   Measure the execution time of all three approaches.

   You can use:

   - time.perf_counter()
   - %timeit (inside Jupyter Notebook)

   Requirements:

   - Use the same input data for all three approaches.
   - Compare execution times.
   - Display the results in a table.
   - Calculate the speed-up achieved by NumPy compared to the normal Python loop.
   - Explain why NumPy performs these operations faster.

   Do not assume a fixed speed-up. Use your actual execution results.

PART F: TEMPERATURE DATA ANALYSIS

6. Mumbai Temperature Analysis

   Simulate 365 daily temperature readings for Mumbai.

   Use the following parameters:

   - Mean temperature: 28°C
   - Standard deviation: 3°C
   - Number of readings: 365

   Use:

   rng.normal()

   Perform the following analysis:

   - Generate 365 temperature readings.
   - Find the hottest temperature.
   - Find the coldest temperature.
   - Identify the day index of the hottest temperature using np.argmax().
   - Identify the day index of the coldest temperature using np.argmin().
   - Count how many days recorded temperatures above 32°C.
   - Calculate the 7-day rolling average using np.convolve().

   Display the results clearly.

   Also explain how np.argmax(), np.argmin() and boolean masking work.

PART G: CONCEPTUAL UNDERSTANDING

7. Create a Markdown section in your notebook explaining(in your words):

   - What is NumPy?
   - What is an ndarray?
   - Difference between Python lists and NumPy arrays.
   - What are shape, ndim, dtype and size?
   - What is vectorization?
   - Why are NumPy operations faster than Python loops?
   - What is array indexing and slicing?
   - Difference between views and copies.
   - Why do NumPy arrays generally use a single data type?
   - What happens when you execute np.array([1, "2", 3.0])?

   Write explanations in your own words with practical examples.

# Day 10 - 
Today's Task: DS-M1-T10 – NumPy II: Aggregations, Broadcasting & Simulation

Today's objective is to analyse multi-dimensional datasets using NumPy aggregations, broadcasting, statistical operations and random simulations.

Please complete the following 7 exercises:

1. MARKS MATRIX – STUDENT PERFORMANCE ANALYSIS

   Generate a NumPy array containing marks for 50 students across 5 subjects.

   Requirements:
   - Generate random marks between 20 and 99.
   - Use a random generator with seed 2026.
   - Calculate subject-wise:
     - Mean
     - Median
     - Standard deviation
     - Maximum marks
   - Calculate each student's total marks and percentage.
   - Identify the top 5 students using np.argsort().
   - Identify the hardest subject (lowest average).
   - Count students who failed at least one subject (marks below 35).

2. NORMALISATION – Z-SCORE & MIN-MAX SCALING

   Using the marks matrix from Exercise 1:

   - Calculate z-scores for every subject using broadcasting.
   - Apply min-max normalisation to scale marks between 0 and 1.
   - Verify the minimum and maximum values after scaling.
   - Explain the difference between z-score normalisation and min-max scaling.
   - Mention practical situations where each method is useful.

3. GRADING SYSTEM USING NUMPY

   Using the student percentages calculated earlier:

   Assign grades using np.select():

   A: 90 and above
   B: 75–89
   C: 60–74
   D: 45–59
   F: Below 45

   Requirements:
   - Assign grades to all 50 students.
   - Count students in each grade using np.unique().
   - Display grade distribution.
   - Calculate the overall pass percentage.

4. DICE ROLL SIMULATION

   Simulate rolling two six-sided dice 100,000 times.

   Requirements:
   - Generate random dice values using NumPy.
   - Calculate the sum of both dice.
   - Estimate the probability of every possible sum (2–12).
   - Compare simulated probabilities with theoretical probabilities.
   - Display the results in a table.
   - Explain why simulated and theoretical probabilities may differ.

5. MONTE CARLO SIMULATION – ESTIMATING PI

   Estimate the value of π using the Monte Carlo method.

   Requirements:
   - Generate random points inside a unit square.
   - Count points that fall inside a quarter circle.
   - Estimate π using the formula:

     π ≈ 4 × (Points inside quarter circle / Total points)

   - Perform simulations with:
     100 points
     1,000 points
     10,000 points
     100,000 points
     1,000,000 points

   - Display the estimated π for every simulation.
   - Calculate the absolute error compared with actual π.
   - Explain how increasing the number of points affects accuracy.

6. CORRELATION – STUDY HOURS VS EXAM SCORES

   Generate a synthetic dataset containing 100 students.

   Requirements:
   - Generate study hours between 1 and 10.
   - Generate exam scores using:

     exam_score = 35 + 5 × hours_studied + noise

   - Calculate correlation using np.corrcoef().
   - Display the correlation coefficient.
   - Interpret whether the relationship is positive, negative or weak.
   - Explain what correlation tells us about two variables.

7. MATRIX MATHEMATICS – STORE REVENUE ANALYSIS

   A shop sells three products across four different stores.

   Create:
   - A quantity matrix of shape (4, 3).
   - A price array of shape (3,).

   Requirements:
   - Calculate revenue generated by each store using matrix multiplication (@).
   - Calculate total revenue across all stores.
   - Identify the highest-revenue store.
   - Explain how matrix multiplication works.
   - Explain the dimensions and shapes involved.

# day 11 - DS-M1-T11 – Introduction to Pandas

Today's objective is to learn how to load datasets into Pandas and answer real-world questions using data selection, filtering and sorting.

📌 Tasks to Complete:

1. Pandas Basics
   - Import Pandas and Seaborn.
   - Load the tips dataset using sns.load_dataset("tips").
   - Explore the dataset using head(), shape, info() and describe().
   - Understand the difference between Series and DataFrame.

2. Data Exploration
   - Find the number of rows and columns.
   - Identify the data type of each column.
   - Calculate the average, minimum and maximum total bill.

3. Data Manipulation
   - Create a new column tip_pct = (tip / total_bill) * 100.
   - Calculate the average tip percentage.
   - Find the 10 bills with the highest tip percentage.
   - Count bills for each day using value_counts().

4. Filtering & Sorting
   - Compare average bills for smokers and non-smokers using boolean filtering.
   - List dinner bills above $30 for parties of 4 or more.
   - Sort the filtered results by total bill.
   - Calculate the combined share of Saturday and Sunday bills.

5. Row & Column Selection
   - Select rows 10–20 and the first three columns using iloc.
   - Retrieve the same data using loc.
   - Understand the difference between loc and iloc.

6. CSV Export
   - Save the filtered dinner bills from Task 4 into big_dinners.csv.
   - Export without the DataFrame index.

# Day 12 - DS-M1-T12 – Week 2 Review: Retail Sales Analyzer

🎯 OBJECTIVE:
Build a Python package that analyses one year of retail sales data using file handling, exception handling, NumPy, Pandas basics and Object-Oriented Programming.

PART A: WEEK 2 CONCEPT SELF-REVIEW

Revise the following topics and write short answers with examples in a separate section of your project README:

1. Difference between file modes "w" and "a".
2. Why should bare except: be avoided?
3. For x = np.arange(12).reshape(3, 4), identify the shapes of x.sum(axis=0) and x.sum(axis=1).
4. What does df.loc[df["city"] == "Pune", "sales"].mean() return?
5. Rewrite a loop that filters odd numbers and multiplies them by 3 using a list comprehension.
6. Why are NumPy operations generally faster than equivalent Python loops?

PART B: MINI-PROJECT – RETAIL SALES ANALYZER

Build the following project:

week-2/saturday/sales_analyzer/

1. DATA GENERATION
   - Create a data/ folder.
   - Generate sales_2025.csv using NumPy.
   - Generate 2,000 orders covering 12 months.
   - Include 5 product categories and 8 cities.
   - Generate quantities between 1 and 10.
   - Use realistic prices for each category.
   - Use a seeded random generator.
   - Intentionally inject approximately 2% invalid rows.

2. DATA LOADER – loader.py
   - Create a function to read the CSV file.
   - Validate each row.
   - Separate valid records and rejected records.
   - Maintain rejection reasons for invalid rows.
   - Reuse your file-handling and exception-handling concepts.

3. SALES REPORT – report.py
   Create a SalesReport class that accepts clean records and provides these methods:

   - total_revenue()
   - revenue_by(field)
   - top_products(n)
   - monthly_trend()
   - best_month()
   - average_order_value()

   Note: monthly_trend() must return a NumPy array containing 12 monthly values.

4. MAIN PROGRAM – main.py
   - Run the complete analysis.
   - Generate output/summary.json.
   - Generate a readable output/report.txt.
   - Display important sales statistics in the terminal.

5. DOCUMENTATION – README.md
   - Explain the project structure.
   - Provide installation and execution instructions.
   - Explain the analysis methods.
   - Include sample output.
   - Add your Week 2 concept self-review answers.

6. BONUS (+2 marks within the 50-mark cap)
   - Load the same CSV using Pandas.
   - Verify that at least three calculated results match your analyzer's output.
# Day 13 : DS-M1-T13 – Pandas Manipulation: GroupBy, Apply & Pivot Tables

Today's objective is to summarise data the way business teams ask for it: by category, by region and by month, using groupby, pivot tables, binning and date handling in Pandas.

DATASET:
Sample Superstore ("Sample - Superstore" from Tableau sample data, also available on Kaggle).

CONCEPTS TO REVISE BEFORE STARTING:
- Split-apply-combine: df.groupby("Region")["Sales"].sum()
- Named aggregations: .agg(total_sales=("Sales", "sum"), orders=("Order ID", "nunique"))
- pd.pivot_table(..., values, index, columns, aggfunc, margins=True)
- New and conditional columns: np.where, pd.cut, pd.qcut
- value_counts(normalize=True), nlargest and nsmallest
- Dates: pd.to_datetime, .dt.year, .dt.month_name(), .dt.dayofweek
- Prefer vectorised operations. Use apply() only when necessary.

Please answer the following 12 business questions:

1. Overall Performance
   - Calculate total sales, total profit and overall profit margin.

2. Regional Performance
   - Calculate sales and profit by region.
   - Identify the region with the best profit margin.

3. Products
   - Find the top 10 products by sales.
   - Find the 10 products with the biggest losses.

4. Category Analysis
   - Calculate sales by category and sub-category.
   - Display the result as a sorted table.

5. Loss-Making Sub-Categories
   - Identify sub-categories that lose money.
   - Is discounting the cause? Compare the average discount of profitable and loss-making orders.

6. Discount Bands
   - Bin Discount into: No discount, 1–20%, 21–40% and above 40%.
   - Show the average profit for each bin.

7. Monthly Trend
   - Calculate the monthly sales trend across all years.
   - Identify which month is usually the strongest.

8. Year-over-Year Growth
   - Calculate year-over-year sales growth (%) by category.

9. Top Customers
   - Find the top 5 customers by profit.
   - Display their order counts.

10. Pivot Table
   - Create a pivot table of profit by sub-category (rows) and region (columns).
   - Include totals using margins=True.

11. Shipping Analysis
   - Calculate average shipping days (Ship Date – Order Date) by ship mode.

12. Your Own Question
   - Write one additional question a store manager would ask and answer it using the data.

REQUIREMENT FOR EVERY QUESTION:
- Code
- Result table
- A one-sentence business takeaway (must be specific and useful, not "sales are high")

# Day 14 : DS-M1-T14 – Data Cleaning: Missing Values, Types, Duplicates & Outliers

Today's objective is to turn a messy dataset into an analysis-ready one, and to document every cleaning decision with a reason.

DATASET:
Titanic – train.csv (Kaggle "Titanic – Machine Learning from Disaster"), or sns.load_dataset("titanic").

CONCEPTS TO REVISE BEFORE STARTING:
- Missing values: df.isna().sum(), df.isna().mean(). Fixes: drop, fill with median or mode, fill by group, add an "is_missing" flag.
- Wrong data types: df.dtypes, pd.to_numeric(errors="coerce"), pd.to_datetime, astype("category").
- Duplicates: df.duplicated().sum(), drop_duplicates() (decide which columns define a duplicate first).
- Inconsistent text: .str.strip().str.lower(), replace using a mapping.
- Outliers: describe(), box plots and the IQR rule.
  IQR = Q3 − Q1. Values below Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR are potential outliers. Investigate first, then cap, transform or remove, with a reason.
- Missing data is information. Cabin is missing for about 77% of passengers, mostly in 3rd class, so a has_cabin flag can be more useful than dropping the column.

Please complete the following 9 tasks:

1. Profile the Data
   - Display shape and data types.
   - Display missing values (count and percentage).
   - Display unique values per column.
   - Check for duplicates.

2. Age (about 20% missing)
   - Compare three strategies:
     A. Overall median.
     B. Median by Pclass and Sex.
     C. Median by the title extracted from Name (Mr, Mrs, Miss, Master).
   - Pick one strategy and justify it with numbers.

3. Embarked (2 missing)
   - Fill the missing values with the mode.
   - Explain why this is reasonable here.

4. Cabin
   - Create has_cabin.
   - Create deck (first letter of Cabin).
   - Drop the raw Cabin column.

5. Fare Outliers
   - Detect outliers using the IQR rule.
   - Look at the extreme rows. Are they errors?
   - Decide what to do and explain your decision.

6. Feature Creation
   - Create family_size = SibSp + Parch + 1.
   - Create is_alone.
   - Extract title from Name and group rare titles as "Rare".

7. Data Types
   - Convert Sex, Embarked and Pclass to the category type.

8. Cleaning Log
   - Create a Markdown table with: step, columns affected, rows affected, reason.
   - Save the cleaned dataset as titanic_clean.csv.

9. Reusable Function
   - Write clean_titanic(df) -> pd.DataFrame that performs every step above.
   - Tomorrow's analysis will reuse it, so the function must reproduce your titanic_clean.csv.

# Day 15 : DS-M1-T15 – Combining & Reshaping Data: Merge, Concat, Melt & Time Series

Today's objective is to join several related tables into one analysis table, reshape data between wide and long formats, and summarise it over time.

DATASET:
Brazilian E-Commerce Public Dataset by Olist (Kaggle). About 45 MB across 9 CSV files.
Tables used today: orders, order_items, customers, products, order_payments and product_category_name_translation.

CONCEPTS TO REVISE BEFORE STARTING:
- Merge: orders.merge(customers, on="customer_id", how="left", validate="many_to_one")
- Join types: inner (only matching rows), left (keep every left row), right (rarely used), outer (everything; use indicator=True to find unmatched records).
- Always check row counts before and after a merge. If a left join increases the row count, the right table has duplicate keys. validate= will catch this.
- Aggregate before you merge (for example, payments have several rows per order).
- pd.concat stacks tables. melt turns wide data into long data. pivot does the reverse.
- Time series: df.resample("M")["revenue"].sum() gives monthly totals. .rolling(3).mean() gives a 3-month moving average.

Please complete the following 9 tasks:

1. Load and Inspect the Tables
   - Load all six tables.
   - For each table, print the shape, the primary key, and whether that key is unique.

2. Relationship Diagram
   - Draw (by hand or in draw.io) a simple diagram showing how the tables connect.
   - Add the image to your notebook.

3. Order-Level Table
   - Build one order_level table: orders + customers (left join) + total payment per order.
   - Aggregate payments first, then merge.
   - Verify that the row count equals the number of orders.

4. Item-Level Table
   - Build an item_level table: order items + products + English category names.

5. Unmatched Records
   - Use an outer merge with indicator=True.
   - Find orders that have no payment record, or payments that have no order.

6. Dates and Delivery
   - Convert the timestamp columns to datetime.
   - Calculate delivery_days.
   - Calculate is_late (delivered after the estimated date).

7. Time Series
   - Using resample, show monthly orders and monthly revenue.
   - Add a 3-month rolling average.

8. Top Lists
   - Find the top 10 product categories by revenue.
   - Find the top 10 states by number of orders.

9. Reshaping
   - Build a wide table of monthly revenue for the top-5 categories.
   - Melt it into long format.

# Day 16 : DS-M1-T16 – Visualisation with Matplotlib: Choosing the Right Chart

Today's objective is to build clear, honest, well-labelled charts with Matplotlib, and to choose the right chart for each question.

DATASET:
Sample Superstore (the same dataset used in Day 13).

CONCEPTS TO REVISE BEFORE STARTING:
- Pick the chart from the question:
  - Change over time → line chart
  - Compare categories → bar chart (horizontal when the labels are long)
  - Distribution of a variable → histogram or box plot
  - Relationship between two numeric variables → scatter plot
  - Share of a whole → stacked bar, or a pie chart with at most 4–5 slices
- Matplotlib object-oriented API: fig, ax = plt.subplots(figsize=(9, 4))
- Rules for honest charts:
  - Bar charts start at zero.
  - Label the axes with units.
  - Use one highlight colour for your main point and grey for the rest.
  - Write a title that states the insight, not just the topic. "West leads sales; Central lags on profit" is better than "Sales by region".

Please complete the following 7 charts:

1. Line Chart
   - Plot monthly sales.
   - Overlay a 3-month rolling average.

2. Horizontal Bar Chart
   - Plot profit by sub-category, sorted.
   - Show loss-making bars in red and the rest in grey.

3. Histogram
   - Plot order Sales.
   - Try both a log scale and normal bins.
   - Explain which is better.

4. Scatter Plot
   - Plot Discount against Profit.
   - Colour the points by category.
   - Write your observation.

5. Grouped Bar Chart
   - Plot sales by region for each category.

6. 2×2 Dashboard
   - Use plt.subplots(2, 2) to combine four charts.
   - Add one overall title.

7. Bad Chart vs Good Chart
   - Recreate one bad chart (a 3-D pie, a truncated axis or a rainbow palette).
   - Then create the corrected version.
   - Explain what was misleading.

# Day 17 : DS-M1-T17 – Seaborn & Data Storytelling

Today's objective is to use Seaborn for fast statistical visualisation, and to arrange charts into a story that leads to a conclusion.

DATASET:
Your cleaned Titanic data from Day 14 (use your clean_titanic() function from cleaning.py).

CONCEPTS TO REVISE BEFORE STARTING:
- Seaborn works directly with DataFrames: sns.set_theme(style="whitegrid")
- Useful plots: histplot (with kde and hue), barplot (shows mean with a 95% confidence interval), boxplot, countplot, heatmap.
- Univariate → bivariate → multivariate: look at one variable first, then pairs, then pairs split by a third variable (hue, col or row).
- sns.catplot and sns.relplot create small multiples automatically.
- Storytelling structure:
  1. Start with the question.
  2. Show the big picture.
  3. Zoom in on the drivers.
  4. Finish with what to do about it.
  Every chart must move the story forward.

Please complete the following 6 tasks:

1. DistributionsX
   - Age: histogram with KDE.
   - Fare: box plot by class.
   - Survival counts: count plot.

2. Survival Drivers
   - Show survival rate by sex, class, embarkation port, is_alone and title.
   - Use bar plots with confidence intervals.

3. Interaction
   - Show survival by class and sex together using catplot with col=.
   - What does it reveal that the single-variable charts did not?

4. Age Effect
   - Create age bands using pd.cut (Child, Teen, Adult, Senior).
   - Show survival rate by age band, split by sex.

5. Correlation Heatmap
   - Plot the correlation of the numeric and encoded features.
   - Write one sentence about the strongest relationships.

6. The Story
   - Choose your five best charts.
   - Write a short narrative (200–300 words) titled "Who survived the Titanic, and why?"
   - Include a chart-by-chart flow and a conclusion.

# Day 18 : DS-M1-T18 – Week 3 Review: Quiz & Full EDA Report

OBJECTIVE:
Demonstrate everything you learned in Week 3 (groupby, merges, data cleaning, Matplotlib and Seaborn) by writing a complete Exploratory Data Analysis (EDA) report on a new dataset.

PART A: QUIZ (20 MARKS)
A closed-book quiz of 10 multiple-choice and 5 short-answer questions covering groupby, merges, missing-value strategies, outliers, chart selection and Seaborn.
Practise with these questions first:
1. A left join of 1,000 orders onto a customer table returns 1,180 rows. What happened, and how do you prevent it?
2. When is filling missing values with the median better than the mean?
3. Which chart would you use to compare the distribution of salaries across five departments?
4. What is the difference between df.groupby("a")["b"].transform("mean") and .agg("mean")?
5. The IQR rule flags 6% of orders as outliers. Should you remove them? What would you check first?

PART B: MINI-PROJECT – EDA REPORT ON A NEW DATASET (30 MARKS)
Pick ONE dataset you have not used yet (from Kaggle):
- Students Performance in Exams – what drives student scores
- Netflix Movies and TV Shows – how Netflix's catalogue has changed
- Zomato Bangalore Restaurants – what makes a restaurant highly rated

Create: month-1/week-3/saturday/eda_report.ipynb

Use this structure:
1. INTRODUCTION
   - Dataset source, size and columns.
   - Three questions you will answer.
2. DATA QUALITY AND CLEANING
   - Profiling.
   - The decisions you took.
   - A cleaning log.
3. UNIVARIATE ANALYSIS
   - Key distributions.
4. BIVARIATE AND MULTIVARIATE ANALYSIS
   - The relationships that answer your questions.
5. KEY INSIGHTS
   - Five numbered findings, each backed by a chart and a number.
6. RECOMMENDATIONS AND LIMITATIONS

Export the report as HTML (File → Save and Export Notebook As → HTML). You will present it in 5 minutes.

# Day 19 : DS-M1-T19 – Descriptive Statistics

Today's objective is to summarise data with the right measures of centre, spread and shape, and to understand what correlation can and cannot tell you.

DATASET:
Students Performance in Exams (Kaggle, 1,000 rows).

CONCEPTS TO REVISE BEFORE STARTING:
- Centre: mean (pulled by extreme values), median (robust), mode. For skewed data such as salaries or house prices, report the median.
- Spread: range, variance, standard deviation, IQR, coefficient of variation (std ÷ mean).
- Shape: skewness (above 0 = long right tail) and kurtosis (heavy tails).
- Relationships: covariance, Pearson correlation r (linear), Spearman correlation (ranks, monotonic).
- Correlation is not causation.
- Example: df["math score"].agg(["mean", "median", "std", "skew", "kurt"])

Please complete the following 7 tasks:

1. Summary Table
   - For each of the three score columns, compute: mean, median, mode, range, variance, standard deviation, IQR, coefficient of variation, skewness and kurtosis.
   - Present them as one tidy table.

2. Your Own Module
   - Compute the same statistics for math score using your own stats_utils.py from Week 1.
   - Confirm that the results match Pandas.

3. Histograms
   - Plot each score's histogram with lines for the mean and the median.
   - Explain the skew you see.

4. Group Comparison
   - Compare scores by gender, test preparation course and lunch type.
   - Which factor shows the biggest gap?

5. Correlation
   - Compute the Pearson and Spearman correlation matrices of the three scores.
   - Show them as heatmaps.

6. Correlation Limits
   - Create a fake dataset where Pearson r ≈ 0 but there is an obvious relationship (for example y = x²).
   - Plot it and explain why r misses it.

7. Correlation vs Causation
   - Write three examples of correlation without causation from everyday Indian life.
   - Name the hidden third factor in each.

# Day 20 : DS-M1-T20 – Probability & Distributions

Today's objective is to reason about uncertainty with probability rules, recognise the common distributions, and see the Central Limit Theorem in action.

CONCEPTS TO REVISE BEFORE STARTING:
- Rules: P(A or B) = P(A) + P(B) − P(A and B). For independent events, P(A and B) = P(A) × P(B). Conditional probability: P(A | B) = P(A and B) ÷ P(B).
- Bayes' theorem: P(A | B) = P(B | A) × P(A) ÷ P(B).
- Distributions and SciPy:
  - Binomial (successes in n trials) – stats.binom
  - Poisson (events in a fixed interval) – stats.poisson
  - Normal (measurements) – stats.norm
  - Uniform – stats.uniform
  - Exponential (time between events) – stats.expon
- Central Limit Theorem: averages of large enough samples are approximately normal, whatever the shape of the original data.

Please complete the following 6 exercises:

1. Probability: By Hand, Then by Simulation
   (a) The probability of at least one six in four rolls of a die.
   (b) The probability that two people in a room of 30 share a birthday.
   (c) A card puzzle of your own choice.
   - Compare each exact answer with a simulation of 100,000 trials.

2. Bayes' Theorem
   - A disease affects 1% of people and a test is 95% accurate. What is the probability of having the disease after a positive result?
   - Spam filter: 40% of email is spam. "free" appears in 60% of spam and 5% of normal mail. What is P(spam | "free")?

3. Binomial
   - A call centre converts 12% of calls. In 50 calls, what is the probability of exactly 5 sales? Of at least 10?
   - Plot the PMF.

4. Poisson
   - A branch receives an average of 3 complaints a day. What is the probability of 0 complaints? Of more than 6?
   - Plot the PMF.

5. Normal
   - Delivery times are N(35, 8²) minutes.
   - What percentage of deliveries take longer than 50 minutes?
   - What time is the 90th percentile?
   - Show the 68–95–99.7 rule with shaded plots.

6. Central Limit Theorem
   - Draw 5,000 samples of size n = 2, 10 and 50 from a strongly skewed exponential distribution.
   - Plot the distribution of the sample means for each n.
   - Explain what changes.

# Day 21 : DS-M1-T21 – Inferential Statistics & A/B Testing

Today's objective is to use samples to draw conclusions about populations, and to decide whether a difference is real or due to chance.

DATASET:
Students Performance in Exams (same as Day 19), plus a simulated A/B test.

CONCEPTS TO REVISE BEFORE STARTING:
- Confidence interval: report it with every estimate, for example "conversion = 11.2% (95% CI 10.1–12.3%)".
- Hypothesis testing in five steps:
  1. State H0 (no effect) and H1 (there is an effect).
  2. Choose the significance level α (usually 0.05).
  3. Pick the test that fits the data.
  4. Compute the test statistic and p-value.
  5. If p < α, reject H0. Otherwise fail to reject. State the conclusion in business language.
- Choosing a test:
  - Two group means → Welch's t-test: stats.ttest_ind(a, b, equal_var=False)
  - Before/after on the same people → paired t-test: stats.ttest_rel
  - Three or more group means → one-way ANOVA: stats.f_oneway
  - Two categorical variables → chi-square: stats.chi2_contingency
  - Two proportions → z-test: statsmodels proportions_ztest
- Type I error (false alarm) and Type II error (missed effect).
- "Statistically significant" does not mean "important". Always report the effect size.

Please complete the following 6 exercises:

1. Confidence Intervals
   - Compute the 95% CI of the mean math score by formula and by bootstrapping (2,000 resamples).
   - Compare the two.

2. t-test
   - Do students who completed the test-preparation course score higher in math?
   - Run Welch's t-test.
   - Report t, p, the mean difference and Cohen's d, with a one-line conclusion.

3. ANOVA
   - Do math scores differ by parental level of education?

4. Chi-Square
   - Is lunch type independent of test preparation course?

5. A/B Test Case
   - Simulate an e-commerce experiment (use a seed): control conversion 10.0% with 8,000 users, variant 11.2% with 8,000 users.
   - Test whether the variant is better.
   - Compute the lift and its confidence interval.
   - Write a 5-line recommendation to a product manager.

6. The Peeking Problem
   - Simulate 1,000 A/A tests (no real difference).
   - Show that checking the p-value every day and stopping at the first p < 0.05 inflates false positives well above 5%.