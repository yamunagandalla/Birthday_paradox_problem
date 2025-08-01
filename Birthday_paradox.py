# Function to calculate falling factorial: days * (days-1) * (days-2) * ... * (days - n + 1)
def nw(days, n):
    r = 1
    for i in range(n):
        r = r * (days - i)
    return r

# List of values for group sizes
a = [15, 25, 35, 45, 55, 65, 75, 85, 95, 105]

# Loop through each value of 'n' in the list
for i in range(len(a)):
    n = a[i]

    # Total number of possible birthday combinations (365^n)
    n_s = 365 ** n

    # Number of favorable outcomes where all birthdays are different
    n_e = nw(365, n)

    # Calculate probability of at least two people having the same birthday
    p_e = 100 - ((n_e) / (n_s)) * 100  # Subtract from 100 to get "at least one match"

    # Print result with only 2 decimal places
    print(f"n: {a[i]} percentage: {p_e:.2f}")
