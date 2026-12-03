import json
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
    def display_into(self):
        return (
            f"User ID: {self.user_id}\n"
            f"Username: {self.username}\n"
            f"User Email: {self.email}\n"
            f"User Age: {self.age}\n"
            f"User Role: {self.role}\n"
        )
        
    def activate(self):
        """Activate user from False to True"""
        self.is_active = True
        
    def deactivate(self):
        """Deactivate user from True to False"""
        self.is_active = False
    
    def change_role(self, role):
        """Change user role"""
        if not self.is_valid_email(role):
            raise ValueError("Please enter a valid email")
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
        if not cls.is_valid_age(age):
            raise ValueError("Please enter a valid age")
        cls.minimum_age = age
    
    @classmethod
    def get_total_users(cls):
        return cls.total_users
    
    @classmethod
    def is_valid_role(cls, role):
        return role in cls.allowed_roles
    
    # =============================
    # Static Methods
    # =============================
    @staticmethod
    def is_valid_username(username):
        """Checks if username is string, characters are more than 3 and username type is sting"""
        return  type(username) is str
    
    @staticmethod
    def is_valid_email(email):
        """Check if email is String, exactly one @, nonempty local part and a domain containing a dot"""
        return type(email) is str and "." in email and "@" in email
    
    @staticmethod
    def is_valid_age(age):
        """Check if age is inter and between 0 to 120"""
        return 0<= age <= 120 and type(age) is int
    
# ==============================
#LOAD USER DATA
# ==============================
def load_users(filename="users.json"):
    try:
        with open(filename, "rt") as file:
            users = json.load(file)
            if not isinstance(users, list):
                raise ValueError("Users must be a list")
            if not users:
                print("No available users!!")
                return []
            return users
    except ValueError as error:
        print(error)
        return []
    except json.JSONDecodeError:
        print("Error Users data is corrupted")
        return None
    except FileNotFoundError:
        return []
user_records = load_users()
print(user_records)
# ==============================
# DATA PROCESSING
# ==============================
# Convert the user records to an object
users = [User.from_dict(record) for record in user_records]

# Filter Active users
active_users = list(filter(lambda user: user.is_active, users))

# Retrive active users with their names
active_usernames = [user.username for user in active_users]
print(f"Active Usernames: {active_usernames}")

# Retrive active administrators
admin_users = [user.username for user in users if user.role == "admin"]
print(admin_users)

# Map user IDs to usernames
username_lookup = {user.user_id: user.username for user in users}
print(username_lookup)

# Extract unique roles
roles = {user.role for user in users}
print(roles)

# Average user age 
if User.get_total_users() == 0:
    average_user_age = 0
else:   
    average_user_age = round(sum(user.age for user in users) / User.get_total_users(), 1)
print(f"Average User Age: {average_user_age}")

# Sorted username by age in descending order
sorted_user_by_age = [user.username for user in sorted(users, key=lambda user: user.age, reverse=True)]
print(sorted_user_by_age)

# Convert all user object into a dictionary and save them in json file

def save_users(users, filename="users.json"):
    user_data = [
    user.to_dict() for user in users
    ]
    with open(filename, "w") as file:
        json.dump(user_data, file, indent=4)
    


# ===================================
# APPLICATION FUNCTIONS
# ============================
# Deactivate user by role
def deactivate_users_by_role(users, role):
    """Deactivates all users with a specified role"""
    # validate if the role exists
    if not role in User.allowed_roles:
        raise ValueError("Please enter a valid user role")
    
    for user in users:
        if user.role == role:
            user.deactivate()

# Test 
deactivate_users_by_role(users, "viewer")

# for user in users:
#     print(user.to_dict())


# Search user by username or email address
def search_users(users, keyword):
    """Search User either with username of email address"""
    value = keyword.lower()
    return [
        user for user in users if value in user.username.lower() or value in user.email.lower()
    ]

# results = search_users(users, "a")
# for result in results:
#     print(result.display_into())

# Generate user report
def generate_user_report(users):
    """Generates user report"""
    # all users
    total_users = User.get_total_users()
    # Check active users after deactivate function
    active_users = list(filter(lambda user: user.is_active, users))
    # Check for editors
    editor_users = [user for user in users if user.role == "editor"]
    # handling empty user collections
    if total_users == 0:
        active_percentage = 0
    else:
        active_percentage = round((len(active_users) / total_users) * 100, 1)
    return{
        "platform_name": User.platform_name,
        "total_users": total_users,
        "active_users": len(active_users),
        "inactive_users": total_users - len(active_users),
        "administrators": len(admin_users),
        "editors": len(editor_users),
        "viewers": total_users - (len(admin_users) + len(editor_users)),
        "average_age": average_user_age,
        "active_percentage": active_percentage
        
    }

# print(generate_user_report(users))

# ==========================================
# EXCEPTION HANDLING TESTS
# ==========================================
# Test - 1: Create a user with invalid email
try:
    invalid_email = User(106, "Flivian", "flivian@example.com", 22, "admin", True)
except ValueError as error:
    print(error)

# Test - 2: Invalid username  
try:
     invalid_username = User(106, "me", "flivian@example.com", 23, "admin", True)
except ValueError as error:
    print(error)

# Test - 3: Invalid age
# try:
#      invalid_email = User(106, "Flivian", "flivian@example.com", 233, "admin", True)
# except ValueError as error:
#     print(error)
# Test - 4: Invalid update email
try:
     user = User(106, "Flivian", "flivian@example.com", 23, "admin", True)
     user.update_email("unknown")
except ValueError as error:
    print(error)
# Test - 5: Invalid Minimum age
try:
     user = User(106, "Flivian", "flivian@example.com", 23, "admin", True)
     user.update_minimum_age(-5)
except ValueError as error:
    print(error)
    
# =============================
# STORAGE FUNCTIONS
# =============================


