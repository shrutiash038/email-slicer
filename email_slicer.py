# Email Slicer - A Python project to extract the username and domain
# from a given email address.

def slice_email(email):
    """
    Takes an email string, validates it, and extracts the username and domain.

    Args:
        email (str): The email address to be sliced.

    Returns:
        tuple or str: A tuple (username, domain) if successful,
                      or a string error message if validation fails.
    """
    # 1. Basic validation: Check if the email contains exactly one '@' symbol
    if email.count('@') != 1:
        return "Error: Invalid email format. Must contain exactly one '@' symbol."

    try:
        # 2. Split the email into two parts using the '@' as the delimiter
        username, domain = email.split('@')

        # 3. Additional validation (optional but recommended for robustness)
        if not username or not domain:
            return "Error: Username or domain cannot be empty."

        # 4. Check for domain structure (must contain at least one dot)
        if '.' not in domain:
            return "Error: Domain appears incomplete (missing a dot)."

        # 5. Return the sliced parts as a tuple
        return (username, domain)

    except ValueError:
        # This error should be covered by the .count('@') check, but acts as a safeguard
        return "Error: An unexpected slicing error occurred."


def main():
    """
    The main function to handle user input and display the results.
    """
    print("---------------------------------------")
    print("       Python Email Slicer Tool        ")
    print("---------------------------------------")

    # Loop to continuously ask for input until the user decides to quit
    while True:
        email_input = input("\nEnter the email address (or type 'quit' to exit): ").strip()

        if email_input.lower() == 'quit':
            print("\nExiting the Email Slicer. Goodbye!")
            break

        if not email_input:
            print("Please enter a valid email address.")
            continue

        result = slice_email(email_input)

        if isinstance(result, str) and result.startswith("Error"):
            # Handle error messages returned from slice_email
            print(f"\n[❌] {result}")
        else:
            # Handle successful result (a tuple)
            username, domain = result
            print("\n[✅] Slicing Successful!")
            print(f"   Username: {username}")
            print(f"   Domain:   {domain}")

        print("---------------------------------------")

if __name__ == "__main__":
    main()
