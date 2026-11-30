def prime_factors(num): 
    divisor=2
    factors=[]
    while num>1:
        if num % divisor == 0: #Find prime factors.
            factors.append(divisor)
            num = num // divisor
        else:
            divisor += 1
    return factors

def is_prime(num):
    if num <= 1: #Check if a number is prime.
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def twin_prime(start, end):
    twin=[]
    step = 1 if start<=end else -1
    for i in range(start, end+step, step):
        if is_prime(i) and is_prime(i+2) and i+2<=max(start, end): #Finding twin-prime pairs between two numbers.
            twin.append([i, i+2])
    return twin

def prime_range(start, end):
    prime=[]
    step = 1 if start<=end else -1
    for i in range(start, end+step, step):
        if is_prime(i): #Reusing is_prime() function to find prime numbers in between two numbers.
            prime.append(i)
    return prime

def menu(): #Main menu
    print("\n" + "="*40)
    print("       PRIME NUMBER TOOLKIT")
    print("="*40)
    print("1. Check Prime Number")
    print("2. Find Prime Numbers in a Range")
    print("3. Find Prime Factors")
    print("4. Find Twin Primes")
    print("5. Exit")
    print("="*40)

running = True
while running:
    menu()
    while True:
        choice = input("Enter your choice >> ")
        if choice in ('1', '2', '3', '4', '5'):
            break
        else:
            print("Invalid choice! Please select between 1-5.")

    if choice == '1':
        num = int(input("Enter a number >> "))
        if is_prime(num):
            print(f"{num} is a prime number.")
        else:
            print(f"{num} is not a prime number.")

    elif choice == '2':
        start = int(input("Enter starting number >> "))
        end = int(input("Enter ending number >> "))
        print(f"Prime numbers in range {start} to {end}")
        for prime in prime_range(start, end):
            print(prime)

    elif choice == '3':
        num = int(input("Enter a number >> "))
        if num < 2:
            print("Enter a number greater than 1.")
        else:
            print(f"Prime factors of {num}")
            for fact in prime_factors(num):
                print(fact)

    elif choice == '4':
        start = int(input("Enter starting number >> "))
        end = int(input("Enter ending number >> "))
        pairs = twin_prime(start, end)

        if pairs:
            print(f"Twin prime pairs between {start} and {end}")
            for pair in pairs:
                print(pair[0], pair[1], sep=" ")
        else:
            print("No twin prime pairs found.")

    else:
        print("Thank you for using Prime Number Toolkit!")
        break

    while True:
        repeat = input("\nContinue using Prime Number Toolkit? (y/n): ").lower()
        if repeat == 'n':
            print("Thank you for using Prime Number Toolkit!")
            running = False #Terminate the whole loop
            break
        elif repeat == 'y':
            break
        else:
            print("Invalid input! Please enter y (yes) or n (no).")