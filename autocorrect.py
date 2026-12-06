from difflib import get_close_matches

def autocorrect(user_input, options):
    user_input = user_input.strip().lower()

    # Find the closest matching option
    matches = get_close_matches(
        user_input,
        options,
        n=1,
        cutoff=0.6
    )

    if not matches:
        return None

    suggestion = matches[0]

    if suggestion != user_input:
        confirm = input(f"Did you mean '{suggestion}'? (y/n): ").lower()

        if confirm != "y":
            return None

    return suggestion
# from autocorrect import autocorrect

# menu = ["pizza", "burger", "momos", "wraps"]

# choice = input("What would you like to eat? ")

# result = autocorrect(choice, menu)

# if result:
#     print("Your selection:", result)
# else:
#     print("Item not recognised!")