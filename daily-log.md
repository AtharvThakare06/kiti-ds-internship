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