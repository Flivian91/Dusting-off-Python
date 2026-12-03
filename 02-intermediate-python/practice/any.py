# Python`s built-in any() functions True if atleast one item in an iterable is truthy and False if all items are falsy or the iterable is empty
# Syntax
# any(iterable)

# 1. Password and Form Validation
password = "Mypassword"

has_number = any(char.isdigit() for char in password)
has_upper = any(char.isupper() for char in password)

if not (has_number and has_upper):
    print("Password needs at least one number and uppercase letter.")

# 2. Spam and Content Moderation
banned_words = {"spam", "scam", "free money"}
comment = "Click here for free money right now!"

is_flagged = any(word in comment.lower() for word in banned_words)
print(is_flagged)

# 3. Role-Based Access Control(Permissions)
user_roles = ["viewer", "editor"]
allowed_roles = {"admin", "editor", "moderator"}

can_edit = any(role in allowed_roles for role in user_roles)
print(can_edit)
