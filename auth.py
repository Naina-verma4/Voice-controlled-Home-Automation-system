"""
Authentication module for user login and registration
"""
import json
import bcrypt
import os
from config import USERS_FILE

class Authentication:
    def __init__(self):
        self.users_file = USERS_FILE
        self.load_users()
    
    def load_users(self):
        """Load users from JSON file"""
        if os.path.exists(self.users_file):
            try:
                with open(self.users_file, 'r') as f:
                    self.users = json.load(f)
            except:
                self.users = {}
        else:
            self.users = {}
            # Create default admin user
            self.create_user("admin", "admin123", is_admin=True)
    
    def save_users(self):
        """Save users to JSON file"""
        with open(self.users_file, 'w') as f:
            json.dump(self.users, f, indent=4)
    
    def hash_password(self, password):
        """Hash a password using bcrypt"""
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    def verify_password(self, password, hashed):
        """Verify a password against its hash"""
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    
    def create_user(self, username, password, is_admin=False):
        """Create a new user"""
        if username in self.users:
            return False, "Username already exists"
        
        hashed_password = self.hash_password(password)
        self.users[username] = {
            "password": hashed_password,
            "is_admin": is_admin,
            "created_at": str(os.path.getmtime(self.users_file)) if os.path.exists(self.users_file) else "now"
        }
        self.save_users()
        return True, "User created successfully"
    
    def authenticate(self, username, password):
        """Authenticate a user"""
        if username not in self.users:
            return False, "Invalid username or password"
        
        if not self.verify_password(password, self.users[username]["password"]):
            return False, "Invalid username or password"
        
        return True, "Login successful"
    
    def user_exists(self, username):
        """Check if user exists"""
        return username in self.users
    
    def is_admin(self, username):
        """Check if user is admin"""
        if username not in self.users:
            return False
        return self.users[username].get("is_admin", False)



