# Simple Interest Calculator using sys.argv with if-else

import sys

# Check if the user has provided exactly 3 arguments
if len(sys.argv) != 4:
    print("Usage: python simple_interest.py <principal> <rate> <time>")
    sys.exit(1)
else:
    # Extract arguments
    principal = float(sys.argv[1])
    rate = float(sys.argv[2])
    time = float(sys.argv[3])

    # Validate inputs
    if principal <= 0:
        print("Principal amount must be greater than 0.")
    elif rate <= 0:
        print("Rate of interest must be greater than 0.")
    elif time <= 0:
        print("Time must be greater than 0.")
    else:
        # Calculate Simple Interest
        simple_interest = (principal * rate * time) / 100
        print("The Simple Interest is:", simple_interest)