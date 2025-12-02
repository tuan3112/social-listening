import sys
import os

# Add current directory to path so we can import modules
sys.path.append(os.getcwd())

try:
    from storage.db import Database
    print("Importing Database module successful.")
except ImportError as e:
    print(f"Error importing Database module: {e}")
    sys.exit(1)

def main():
    print("Verifying MongoDB connection...")
    db = Database()
    if db.check_connection():
        print("SUCCESS: Connected to MongoDB.")
    else:
        print("FAILURE: Could not connect to MongoDB. Please ensure it is running.")

if __name__ == "__main__":
    main()
