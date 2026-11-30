def prime_factors(num):
    divisor=2
    factors=[]
    while num>1:
        if num % divisor == 0:
            factors.append(divisor)
            num = num // divisor
        else:
            divisor += 1
    return factors

def is_prime(num):
    #Check if a number is prime.
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def twin_prime(start, end):
    twin=[]
    for i in range(start, end+1):
        if is_prime(i) and is_prime(i+2) and i+2<=end:
            twin.append([i, i+2])
    return twin

def prime_range(start, end):
    prime=[]
    for i in range(start, end+1):
        if is_prime(i):
            prime.append(i)
    return prime

def menu():
    print("\n" + "="*40)
    print("       PRIME NUMBER TOOLKIT")
    print("="*40)
    print("1. Check Prime Number")
    print("2. Find Prime Numbers in a Range")
    print("3. Find Prime Factors")
    print("4. Find Twin Primes")
    print("5. Exit")
    print("="*40)

while True:
    menu()
    choice = input("Enter your choice: ")

    if choice == '1':
        num = int(input("Enter a number: "))
        if is_prime(num):
            print(num, "is a prime number.")
        else:
            print(num, "is not a prime number.")

    elif choice == '2':
        start = int(input("Enter starting number: "))
        end = int(input("Enter ending number: "))
        print("Prime numbers:", prime_range(start, end))

    elif choice == '3':
        num = int(input("Enter a number: "))
        if num < 2:
            print("Enter a number greater than 1.")
        else:
            print("Prime factors:", prime_factors(num))

    elif choice == '4':
        start = int(input("Enter starting number: "))
        end = int(input("Enter ending number: "))
        pairs = twin_prime(start, end)

        if pairs:
            print("Twin prime pairs:")
            for pair in pairs:
                print(pair[0], pair[1], sep=", ")
        else:
            print("No twin prime pairs found.")

    elif choice == '5':
        print("Thank you for using Prime Number Toolkit!")
        break

    else:
        print("Invalid choice! Please select 1-5.")
        continue

    while True:
        repeat = input("\nContinue using Prime Number Toolkit? (y/n): ").lower()
        if repeat == 'n':
            print("Thank you for using Prime Number Toolkit!")
            exit()
        elif repeat == 'y':
            break
        else:
            print("Invalid input.")