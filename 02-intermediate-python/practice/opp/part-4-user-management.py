class User:
    # class attributes
    platform_name = "TechHub"
    minimum_age = 18
    total_users = 0
    allowed_roles = ("admin", "editor", "viewer")
    
    def __init__(self, user_id, username, email, age, role="viewer", is_active=True):
        # TODO Validation of age, email, role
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
            f"User ID: {self.user_id}"
            f"Username: {self.username}"
            f"User Email: {self.email}"
            f"User Age: {self.age}"
            f"User Role: {self.role}"
        )
        
    def activate(self):
        """Activate user from False to True"""
        self.is_active = True
        
    def deactivate(self):
        """Deactivate user from True to False"""
        self.is_active = False
    
    def change_role(self, role):
        """Change user role"""
        # TODO validate if the role exists
        self.role = role
        
    def update_email(self, email):
        """Update user email"""
        # TODO validate if the email is valid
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
        # TODO validate age entered by user
        cls.minimum_age = age
    
    @classmethod
    def get_total_users(cls):
        return cls.total_users
    
    # =============================
    # Static Methods
    # =============================
    @staticmethod
    def is_valid_username(username):
        """Checks if username is string, characters are more than 3 and username type is sting"""
        return username.strip() and len(username) >= 3 and type(username) is str
    
    @staticmethod
    def is_valid_email(email):
        """Check if email is String, exactly one @, nonempty local part and a domain containing a dot"""
        return type(email) is str and "@" not in email and " " in email and "@" in email
    
    @staticmethod
    def is_valid_age(age):
        """Check if age is inter and between 0 to 120"""
        return 0<= age <= 120 and type(age) is int
    
    @staticmethod
    def is_valid_role(role):
        pass