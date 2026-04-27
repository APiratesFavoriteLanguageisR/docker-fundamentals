import random

def generate_random_number():
    number_of_digits = input("Enter the number of digits for the random number: ")
    if not number_of_digits.isdigit() or int(number_of_digits) <= 0:
        print("Please enter a valid positive integer.")
        return None
    number_of_digits = int(number_of_digits)
    lower_bound = 10**(number_of_digits - 1)
    upper_bound = 10**number_of_digits - 1
    random_number = random.randint(lower_bound, upper_bound)
    return random_number

if __name__ == "__main__":
    random_number = generate_random_number()
    if random_number is not None:
        print(f"Generated random number: {random_number}")