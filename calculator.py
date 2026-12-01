try:
    bill = float(input("Enter bill amount: $"))
    tip = float(input("Enter tip percentage: "))
    people = int(input("Number of people: "))

    if bill < 0 or tip < 0 or people < 1:
        print("Please enter valid numbers.")
    else:
        tip_amount = bill * tip / 100
        total = bill + tip_amount

        print(f"Tip: ${tip_amount:.2f}")
        print(f"Total: ${total:.2f}")
        print(f"Per person: ${total / people:.2f}")


        # Compare common tip percentages to help users choose.
        print("\nTip comparison:")
        for rate in [15, 18, 20]:
            print(f"{rate}% tip: ${bill * rate / 100:.2f}")

except ValueError:
    print("Please enter numbers only.")
