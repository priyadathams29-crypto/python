"""P32: Normalize case and spaces and check a phrase for palindrome status."""
phrase=input("Enter a phrase: ")
normalized="".join(ch.lower() for ch in phrase if ch.isalnum())
if not normalized: print("No letters or digits to check.")
else: print("Palindrome" if normalized==normalized[::-1] else "Not a palindrome")
