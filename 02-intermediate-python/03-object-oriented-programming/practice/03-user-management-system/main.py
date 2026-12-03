import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(exist_ok=True)

USERS_FILE = DATA_DIR / "users.json"
TEST_USERS_FILE = DATA_DIR / "test_users.json"

class User:
    # class attributes
    platform_name = "TechHub"
    minimum_age = 18
    total_users = 0
    allowed_roles = ("admin", "editor", "viewer")
    
    def __init__(self, user_id, username, email, age, role="viewer", is_active=True):
        # TODO Validation of age, email, role
        if not self.is_valid_email(email):
            raise ValueError("Please enter a valid email")
        
        if not self.is_valid_username(username):
            raise ValueError("Username must be more than 2")
        
        if not self.is_valid_age(age):
            raise ValueError("Please enter a valid age")
        
        if age < self.minimum_age:
            raise ValueError(f"Minimum age required age is {self.minimum_age}")
        
        if not self.is_valid_role(role):
            raise ValueError("Please enter a valid role")
        # Instance attributes
        self.user_id = user_id
        self.username = username
        self.email = email
        self.age = age
        self.role = role
        self.is_active = is_active
        
        # Increment total users
        User.total_users += 1
        
        # =========================
        # Instance Mathods
        # =========================
    def display_info(self):
        return (
            f"User ID: {self.user_id}\n"
            f"Username: {self.username}\n"
            f"User Email: {self.email}\n"
            f"User Age: {self.age}\n"
            f"User Role: {self.role}\n"
            f"Active Status: {self.is_active}\n"
        )
        
    def activate(self):
        """Activate user from False to True"""
        self.is_active = True
        
    def deactivate(self):
        """Deactivate user from True to False"""
        self.is_active = False
    
    def change_role(self, role):
        """Change user`s role"""
        if not self.is_valid_role(role):
            raise ValueError("Please enter a valid role")
        self.role = role
        
    def update_email(self, email):
        """Update user email"""
        if not self.is_valid_email(email):
            raise ValueError("Please enter a valid email")
        self.email = email
    
    def to_dict(self):
        """Converts a Object data to Dictionary"""
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email,
            "age": self.age,
            "role": self.role,
            "is_active": self.is_active
        }
    
    def is_admin(self):
        """Checks if the user is admin"""
        return self.role == "admin"
    
    
    # ==========================
    # Class Methods
    # ==========================
    @classmethod
    def from_dict(cls, data):
        """Coverts a Dictionary to a Object data"""
        return cls(
            data["user_id"],
            data["username"],
            data["email"],
            data["age"],
            data.get("role", "viewer"),
            data.get("is_active", True)
        )
    
    @classmethod
    def update_minimum_age(cls, age):
        """Update minimum of the class"""
        if not cls.is_valid_age(age):
            raise ValueError("Minimum age must be an integer between 0 and 120")
        
        cls.minimum_age = age
    
    @classmethod
    def get_total_users(cls):
        """Gets the total available users"""
        return cls.total_users
    
    @classmethod
    def is_valid_role(cls, role):
        """Returns True if the role is valid"""
        return role in cls.allowed_roles
    
    # =============================
    # Static Methods
    # =============================
    @staticmethod
    def is_valid_username(username):
        """Checks if username is string, characters are more than 3 and username type is sting"""
        return (
            isinstance(username, str) and
            len(username) >= 3 and 
            not any(char.isspace() for char in username) #Check if the username has spaces
        )
    
    @staticmethod
    def is_valid_email(email):
        """Check if email is String, exactly one @, nonempty local part and a domain containing a dot"""
        if not isinstance(email, str):
            return False
        if email.count("@") != 1:
            return False
        local_part, domain = email.split("@")
        return bool(local_part) and "." in domain  
    @staticmethod
    def is_valid_age(age):
        """Check if age is integer and between 0 to 120."""
        return type(age) is int and 0 <= age <= 120 
    
# ==============================
#LOAD USER DATA
# ==============================
def load_users(filename=USERS_FILE):
    """Load and reconstruct user objects"""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            records = json.load(file)
            
            if not isinstance(records, list):
                raise ValueError("Users records must be a list")
            
            return [
                User.from_dict(record) for record in records
                ]
    except FileNotFoundError:
        return []
    
    except json.JSONDecodeError:
        print("Error Users data is corrupted")
        return None
    
    except (ValueError, TypeError, KeyError) as error:
        print(f"Invalid user records: {error}")
        return None
    
    except OSError as error:
        print(f"Unable to read file: {error}")
        return None
    
users = load_users()
if users is None:
    print("Loading failed. Existing data will not overwritten")
    raise SystemExit(1)
else:
    print(f"Loaded {len(users)} users")

# ==============================
# DATA PROCESSING
# ==============================
# Convert the user records to an object

# Filter Active users
active_users = list(filter(lambda user: user.is_active, users))

# Retrive active users with their names
active_usernames = [user.username for user in active_users]
print(f"Active Usernames: {active_usernames}")

# Retrive active administrators
admin_users = [user.username for user in active_users if user.is_admin()]
print(admin_users)

# Map user IDs to usernames
username_lookup = {user.user_id: user.username for user in users}
print(username_lookup)

# Extract unique roles
roles = {user.role for user in users}
print(roles)

# Average user age 
if not users:
    average_user_age = 0.0
else:   
    average_user_age = round(sum(user.age for user in users) / len(users), 1)
print(f"Average User Age: {average_user_age}")

# Sorted username by age in descending order
sorted_user_by_age = [user.username for user in sorted(users, key=lambda user: user.age, reverse=True)]
print(sorted_user_by_age)

# Convert all user object into a dictionary 
user_data = list(
    map(lambda user: user.to_dict(), users)
)

def save_users(users, filename=USERS_FILE):
    
    if users is None:
        raise ValueError('Cannot save after a failed load')
    
    user_data = [
    user.to_dict() for user in users
    ]
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(user_data, file, indent=4)
            
        return True
    except  OSError as error:
        print(f'Unable to save users: {error}')
        return False
    
# ===================================
# APPLICATION FUNCTIONS
# ============================
# Deactivate user by role
def deactivate_users_by_role(users, role):
    """Deactivates all users with a specified role"""
    # validate if the role exists
    if not User.is_valid_role(role):
        raise ValueError("Please enter a valid user role")
    
    for user in users:
        if user.role == role and user.is_active:
            user.deactivate()

# Test 
deactivate_users_by_role(users, "viewer")



# Search user by username or email address
def search_users(users, keyword):
    """Search User either with username of email address"""
    value = keyword.lower()
    return [
        user for user in users if value in user.username.lower() or value in user.email.lower()
    ]

# results = search_users(users, "a")
# for result in results:
#     print(result.display_info())

# Generate user report
def generate_user_report(users):
    """Generates user report from the supplied collection."""
    # all users
    total_users = len(users)
    
    # counts active users
    active_users = sum(1 for user in users if user.is_active)
    
    # Counts admins
    administrators = sum(1 for user in users if user.is_admin())
    
    # Counts editors
    editors = sum(1 for user in users if user.role == "editor")
    
    # Counts viewers
    viewers = sum(1 for user in users if user.role == "viewer")
    # handling empty user collections
    if total_users == 0:
        average_age = 0.0
        active_percentage = 0.0
    else:
        average_age = round(sum(user.age for user in users) / total_users, 1)
        active_percentage = round((active_users / total_users) * 100, 1)
    return{
        "platform_name": User.platform_name,
        "total_users": total_users,
        "active_users": active_users,
        "inactive_users": total_users - active_users,
        "administrators": administrators,
        "editors": editors,
        "viewers": viewers,
        "average_age": average_age,
        "active_percentage": active_percentage
        
    }

print(generate_user_report(users))

# ==========================================
# EXCEPTION HANDLING TESTS
# ==========================================
# Test - 1: Invalid email
try:
    User(106, "Flivian", "@example.com", 22, "admin", True)
    
except ValueError as error:
    print(f"Test 1 passed: {error}")
    
else:
    print("Test 1 failed: Invalid email accepted")

# Test - 2: Invalid username  
try:
    User(106, "me", "flivian@example.com", 23, "admin", True)
    
except ValueError as error:
    print(f"Test 2 passed: {error}")
    
else:
    print("Test 2 failed: Invalid username accepted")

# Test - 3: Invalid age
try:
    User(106, "Flivian", "flivian@example.com", 300, "admin", True)
    
except ValueError as error:
    print(f"Test 3 passed: {error}")
    
else:
    print("Test 3 failed: Invalid age accepted")
    
# Test -4: Platform Minimum age 
try:
    User(106, "Flivian", "flivian@example.com", 5, "admin", True)
    
except ValueError as error:
    print(f"Test 4 passed: {error}")
    
else:
    print("Test 4 failed: Invalid age accepted")
    
# Test - 5: Invalid update email
if users:
    user = users[0]
        
    original_email = user.email
    original_count = User.get_total_users()
    original_role = user.role
        
    try:
        user.update_email("@.com")
    except ValueError as error:
        print(f"Test 5 passed: {error}")
        
    else:
        print("Test 5 failed: Invalid email accepted")

    print("Email unchanged:", user.email == original_email)
    print("Total user unchanged:", User.get_total_users() == original_count)
    
    # Test - 6: Invalid Minimum age
    try:
        User.update_minimum_age(-5)
    except ValueError as error:
        print(f"Test 6 passed: {error}")
    else:
        print("Test 6 failed: Invalid platform minimum age")
    
    # Test - 7: Invalid role
    try:
        user.change_role("uknown")
    except ValueError as error:
        print(f"Test 7 passed: {error}")
    else:
        print("Test 7 failed: Invalid role")
else:
    print("No users available for update tests")   

# Test the Save function using the round-trip test
if save_users(users, TEST_USERS_FILE):
    print("Users saved successfully")

    loaded_users = load_users("test_users.json")

    if loaded_users is not None:
        print("Users loaded successfully")

        original_data = [
            user.to_dict() for user in users
        ]

        loaded_data = [
            user.to_dict() for user in loaded_users
        ]

        print("Data matches:", original_data == loaded_data)