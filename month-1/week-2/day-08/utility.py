print("utility.py file is load ")

def add(a, b):
    return a + b

def average(numbers):
    return sum(numbers) / len(numbers)

def even(number):
    return number % 2 == 0

def reverse(text):
    return text[::-1]

def celsius_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

if __name__ == "__main__":
    print("print becouse of direct run in terminal")
    print(" Add:", add(10, 5))
