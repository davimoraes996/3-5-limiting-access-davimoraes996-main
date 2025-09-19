# Step 1: Read credentials from authorized_users.txt
users = []  # List to hold user dictionaries

try:
    with open("authorized_users.txt", "r") as fileHandle:
        data = fileHandle.readlines()
        for d in data:
            tmp = d.strip().split(",")  # Remove newline and split
            user = {}  # New dictionary for each user
            user['username'] = tmp[0]
            user['pass'] = tmp[1]
            user['level'] = int(tmp[2])
            users.append(user)
except FileNotFoundError:
    print("Error: authorized_users.txt not found.")
    exit()

# Step 2: Prompt for credentials
input_username = input("Enter your username: ")
input_password = input("Enter your password: ")

# Step 3: Check credentials
authorized = False
for u in users:
    if u['username'] == input_username and u['pass'] == input_password:
        authorized = True
        break  # No need to check further once authorized

# Step 4: Conditional access
if authorized:
    print("Access granted. Running program...")
    
    import math

    print('Welcome to the Fertilizer Calculator! I will ask you for the length and width of four rectangular sections. Please enter your measurements in feet (numbers only, please). If you do not have a particular section, simply enter zero (0) for those dimensions! Press ENTER to start!')
    # The beginning print statement has been written, WRITE YOUR CODE BELOW:
    # TO-DO Collect dimensions
    Front_section_length = float(input('Enter the length of the front section: '))
    Front_section_width = float(input('Enter the width of the front section: '))
    Back_section_length = float(input('Enter the length of the back section: '))
    Back_section_width = float(input('Enter the width of the back section: '))
    Left_section_length = float(input('Enter the length of the left section: '))
    Left_section_width = float(input('Enter the width of the left section: '))
    Right_section_length = float(input('Enter the length of the right section: '))
    Right_section_width = float(input('Enter the width of the right section: '))

    # TO-DO Calculate areas
    Calculate_front_area = Front_section_length * Front_section_width
    Calculate_back_area = Back_section_length * Back_section_width
    Calculate_left_area = Left_section_length * Left_section_width
    Calculate_right_area = Right_section_length * Right_section_width

    # TO-DO Total area
    Calculate_total_area = Calculate_front_area + Calculate_back_area + Calculate_left_area + Calculate_right_area

    # TO-DO Calculate the number of bags of fertilizer
    Bags_of_fertilizer = math.ceil(Calculate_total_area / 2000)

    # TO-DO Calculate the cost of fertilizer
    Bags_of_fertilizer_cost = Bags_of_fertilizer * 27

    # TO-DO Calculate labor hours and cost
    Hours_of_labor = math.ceil(Calculate_total_area / 2500)
    Labor_cost = Hours_of_labor * 20

    # TO-DO Total cost
    Total_cost = Bags_of_fertilizer_cost + Labor_cost

    # TO-DO Calculate the amount of nitrogen and potassium
    Nitrogen_applied = Calculate_total_area / 2000
    Potassium_applied = Calculate_total_area / 2000 * 0.125

    # TO-DO Output the results
    print(f'\nThe total area to be fertilized is {int(Calculate_total_area)} square feet.')
    print(f'You will need to purchase {Bags_of_fertilizer} bags of fertilizer')
    print(f'for a total fertilizer cost of ${f"{Bags_of_fertilizer_cost:.2f}"}.')
    print(f'You will need {Hours_of_labor} hours of labor')
    print(f'for a total labor cost of ${f"{Labor_cost:.2f}"}.')
    print(f'The total cost of the project is ${f"{Total_cost:.2f}"}.')
    print(f'You will be applying {f"{Nitrogen_applied:.3f}"} pounds of nitrogen')
    print(f'and {f"{Potassium_applied:.3f}"} pounds of potassium to your lawn.')

else:
    print("Error: Invalid credentials. Access denied.")
    exit()

#the end
