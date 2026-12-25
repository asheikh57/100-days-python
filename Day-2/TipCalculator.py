if __name__ == "__main__":
    print("Welcome to the tip calculator!")
    bill = float(input("What was the total bill? $"))
    percent = int(input("How much tip would you like to give? 10, 12, or 15? ")) / 100
    num_ppl = int(input("How many people to split the bill? "))
    per_person = round((bill * (1 + percent)) / num_ppl, 2)
    print(f"Each person should pay: ${per_person}")
