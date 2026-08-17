import os

# Get the absolute path of the project root folder
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

# Define the absolute database path
DB_PATH = os.path.join(PROJECT_ROOT, 'database', 'inventory.db')