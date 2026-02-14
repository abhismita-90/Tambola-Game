import random

# Generate Automatic Tambola Ticket
def generate_ticket():
    ticket = [[0 for _ in range(9)] for _ in range(3)]
    
    columns = [list(range(i*10+1, i*10+11)) for i in range(9)]
    columns[0] = list(range(1, 10))
    columns[8] = list(range(80, 91))

    for col in columns:
        random.shuffle(col)

    for row in range(3):
        selected_cols = random.sample(range(9), 5)
        for col in selected_cols:
            ticket[row][col] = columns[col].pop()

    return ticket


# Create Manual Ticket
def manual_ticket():
    print("\nEnter 15 unique numbers between 1-90")
    print("Each row must contain 5 numbers")
    
    ticket = [[0 for _ in range(9)] for _ in range(3)]
    used_numbers = []

    for row in range(3):
        while True:
            nums = input(f"Enter 5 numbers for row {row+1} (space separated): ").split()
            
            if len(nums) != 5:
                print("❌ Please enter exactly 5 numbers.")
                continue

            nums = list(map(int, nums))

            if any(n < 1 or n > 90 for n in nums):
                print("❌ Numbers must be between 1-90.")
                continue

            if any(n in used_numbers for n in nums):
                print("❌ Duplicate number detected.")
                continue

            used_numbers.extend(nums)

            cols = random.sample(range(9), 5)
            for i in range(5):
                ticket[row][cols[i]] = nums[i]
            break

    return ticket


# Print Ticket
def print_ticket(ticket):
    for row in ticket:
        for num in row:
            if num == 0:
                print("  ", end=" ")
            else:
                print(f"{num:2}", end=" ")
        print()
    print()


# Check Line
def check_line(row, called):
    return all(num in called for num in row if num != 0)


# Check Full House
def check_full_house(ticket, called):
    all_nums = [num for row in ticket for num in row if num != 0]
    return all(num in called for num in all_nums)


# Winner Reveal Function
def reveal_winner(title, name):
    print("\n🎉 Are you excited to see the winner? 🎉")
    input("Press Enter to reveal the winner...")
    print(f"\n🏆 {title} Winner is: {name} 🎊\n")


# ---------------- MAIN PROGRAM ----------------

print("🎉 Welcome to Multiplayer Tambola 🎉")

num_players = int(input("Enter number of players: "))
players = {}

for i in range(1, num_players + 1):
    name = input(f"\nEnter name of Player {i}: ")
    
    choice = input("Create ticket (1) Automatically or (2) Manually? ")
    
    if choice == "2":
        ticket = manual_ticket()
    else:
        ticket = generate_ticket()
    
    players[name] = ticket
    
    print(f"\n🎫 Ticket for {name}:")
    print_ticket(ticket)

numbers = list(range(1, 91))
random.shuffle(numbers)

called_numbers = []

winners = {
    "Top": None,
    "Middle": None,
    "Bottom": None,
    "Full House": None
}

print("\n🎉 Game Started 🎉")

while numbers:
    user_input = input("\nPress Enter to draw next number OR type a number (1-90): ")

    if user_input == "":
        number = numbers.pop()
    else:
        if not user_input.isdigit():
            print("Invalid input! Enter a number between 1-90.")
            continue
        
        number = int(user_input)
        if number not in numbers:
            print("Number already called or invalid!")
            continue
        numbers.remove(number)

    print("📢 Number Called:", number)
    called_numbers.append(number)

    for name, ticket in players.items():

        if winners["Top"] is None and check_line(ticket[0], called_numbers):
            winners["Top"] = name
            reveal_winner("Top Line", name)

        if winners["Middle"] is None and check_line(ticket[1], called_numbers):
            winners["Middle"] = name
            reveal_winner("Middle Line", name)

        if winners["Bottom"] is None and check_line(ticket[2], called_numbers):
            winners["Bottom"] = name
            reveal_winner("Bottom Line", name)

        if winners["Full House"] is None and check_full_house(ticket, called_numbers):
            winners["Full House"] = name
            reveal_winner("FULL HOUSE", name)
            print("🎉 Game Over 🎉")
            exit()
