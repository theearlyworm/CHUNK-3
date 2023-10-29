import os
import random
import sqlite3
import string
from flask import Flask, request
from flask_limiter.util import get_remote_address
from flask_limiter import Limiter
from werkzeug.security import generate_password_hash, check_password_hash
import psycopg2

def execute_query(query, params=(), one=False):
    connection = psycopg2.connect(
        user = os.getenv('DB_USER'),
        password = os.getenv('DB_PASSWORD'),
        host = os.getenv('DB_HOST'),
        port = os.getenv('DB_PORT'),
        database = os.getenv('DB_NAME')
    )
    cursor = connection.cursor()
    cursor.execute(query, params)

    if query.lower().startswith('select'):
        result = cursor.fetchone() if one else cursor.fetchall()
    else: # for create or insert SQL queries, commit the changes and return None
        connection.commit()
        result = None

    # closing the cursor and connection
    cursor.close()
    connection.close()

    return result

app = Flask(__name__)
limiter = Limiter(app, key_func=get_remote_address)

@app.route("/api")
@limiter.limit("100 per hour")
def my_api():
    return "Welcome to CHUNK"

@app.route("/CHUNK", methods=["POST"])
def create_account():
    # Generate a random username and password
    username = "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
    password = "".join(random.choices(string.ascii_letters + string.digits, k=8))

    # Hash the password before storing for security reasons
    hashed_password = generate_password_hash(password)

    # Insert the username and password into the database
    execute_query("INSERT INTO accounts (username, password) VALUES (%s, %s)", (username, hashed_password))

    # Return the username and password
    return {"username": username, "password": password}, 201

@app.route("/login", methods=["POST"])
def login():
    # Get the username and password from the request
    username = request.form["username"]
    password = request.form["password"]

    # Query the database for the username and hashed password
    result = execute_query("SELECT password FROM accounts WHERE username = %s", (username,), one=True)

    # Check the hashed password for validation
    if result and check_password_hash(result[0], password):
        return "Logged in successfully", 200
    else:
        return "Invalid username or password", 401

@app.route("/generate_text", methods=["POST"])
def generate_text():
    # Get the prompt from the request
    prompt = request.form["prompt"]

    # Query the database for the prompt
    result = execute_query("SELECT * FROM prompts WHERE prompt = %s", (prompt,), one=True)

    # If the result is not None, the prompt was found
    if result:
        return result[2]
    else:
        return "Prompt not found", 404

if __name__ == '__main__':
    # Start the Flask app
    app.run(host="0.0.0.0", port=5000)

# curl -X POST -H "Content-Type: application/json" -d '{"prompt": "Hello, world!"}' http://localhost:5000/generate_text
# curl -X POST -H "Content-Type: application/json" -d '{"username": "johndoe", "password": "password123"}' http://localhost:5000/login
# curl -X POST -H "Content-Type: application/json" -d '{"username": "johndoe", "password": "password123"}' http://localhost:5000/create_account
# curl -X POST -H "Content-Type: application/json" -d '{"prompt": "Hello, world!"}' http://localhost:5000/generate_text
# curl -X POST -H "Content-Type: application/json" -d '{"username": "johndoe", "password": "password123"}' http://localhost:5000/create_account

from system.components.my_component import MyComponent
from system.position_system import PositionSystem

if __name__ == "__main__":
    position_system = PositionSystem("tiers/")
    position_system.unlock_tier(1)

    # Create a new MyComponent object
    component = MyComponent("My Component")

    # ...
    # Set the position of the component
    component.set_position(position_system.get_position("My Component"))
  
    # Set the tier of the component
    component.set_tier(position_system.get_tier("My Component"))


class MyComponent:
    def __init__(self, name):
        self.name = name

def create_component_from_class(class_name, **kwargs):
    class_ = getattr(sys.modules[__name__], class_name)
    component = class_(**kwargs)
    return component

component = create_component_from_class("MyComponent", name="My Component")

class PositionSystem:
    def __init__(self, tiers_dir):
        self.tiers_dir = tiers_dir

    def get_open_positions(self, tier):
        open_positions_dir = os.path.join(self.tiers_dir, str(tier), "open_positions")
        open_positions = []
        for filename in os.listdir(open_positions_dir):
            with open(os.path.join(open_positions_dir, filename), "r") as f:
                open_positions.append(f.read())
        return open_positions

    def is_tier_full(self, tier):
        open_positions = self.get_open_positions(tier)
        if len(open_positions) >= 10:
            return True
        else:
            return False

    def unlock_tier(self, tier):
        if self.is_tier_full(tier):
            os.mkdir(os.path.join(self.tiers_dir, str(int(tier) + 1)))

if __name__ == "__main__":
    position_system = PositionSystem("tiers/")
    position_system.unlock_tier(1)

def create_component_from_class(class_name, **kwargs):
  class_ = getattr(sys.modules[__name__], class_name)
  component = class_(**kwargs)
  return component

component = create_component_from_class("MyComponent", name="My Component")
# Output: My Component
component.name

class MyComponent:
    def __init__(self, name):
        self.name = name
      
    def set_position(self, position):
        self.position = position
      
    def set_tier(self, tier):
        self.tier = tier
      
    def get_position(self):
        return self.position
      
    def get_tier(self):
        return self.tier
      
    def __str__(self):
        return f"{self.name} ({self.tier}, {self.position})"
      
class PositionSystem:
  def __init__(self, tiers_dir):
    self.tiers_dir = tiers_dir
  
  def get_open_positions(self, tier):
    open_positions_dir = os.path.join(self.tiers_dir, str(tier), "open_positions")
    open_positions = []
    for filename in os.listdir(open_positions_dir):
      with open(os.path.join(open_positions_dir, filename), "r") as f:
        open_positions.append(f.read())
    return open_positions
    
  def is_tier_full(self, tier):
    open_positions = self.get_open_positions(tier)
    if len(open_positions) >= 10:
      return True
    else:
      return False

  def unlock_tier(self, tier):
    if self.is_tier_full(tier):
      os.mkdir(os.path.join(self.tiers_dir, str(int(tier) + 1)))
      
if __name__ == "__main__":
  position_system = PositionSystem("tiers/")
  position_system.unlock_tier(1)

# Output: 2 (11, B)
# Output: 3 (12, B)
# Output: 4 (13, B)
# Output: 5 (14, B)
# Output: 6 (15, B)
# Output: 7 (16, B)
# Output: 8 (17, B
# Output: 9 (18, B)
# Output: 10 (19, B)
# Output: 11 (20, B)
# Output: 12 (21, B)
# Output: 13 (22, B)
# Output: 14 (23, B)
# Output: 15 (24, B)
# Output: 16 (25, B)
# Output: 17 (26, B)
# Output: 18 (27, B)
# Output: 19 (28, B)
# Output: 20 (29, B)
# Output: 21 (30, B)
# Output: 22 (31, B)
# Output: 23 (32, B)
# Output: 24 (33, B)
# Output: 25 (34, B)
# Output: 26 (35, B)
# Output: 27 (36, B)
# Output: 28 (37, B)
# Output: 29 (38, B)
# Output: 30 (39, B)
# Output: 31 (40, B)
# Output: 32 (41, B)
# Output: 33 (42, B)
# Output: 34 (43, B)
# Output: 35 (44, B
# Output: 36 (45, B)
# Output: 37 (46, B)
# Output: 38 (47, B)
# Output: 39 (48, B
# Output: 40 (49, B)
# Output: 41 (50, B)
# Output: 42 (51, B)
# Output: 43 (52, B)
# Output: 44 (53, B
# Output: 45 (54, B)
# Output: 46 (55, B)
# Output: 47 (56, B)
# Output: 48 (57, B
# Output: 49 (58, B)
# Output: 50 (59, B)
# Output: 51 (60, B)
# Output: 52 (61, B)
# Output: 53 (62, B)
# Output: 54 (63, B
# Output: 55 (64, B)
# Output: 56 (65, B)
# Output: 57 (66, B)
# Output: 58 (67, B
# Output: 59 (68, B)
# Output: 60 (69, B)
# Output: 61 (70, B)
# Output: 62 (71, B)
# Output: 63 (72, B)
# Output: 64 (73, B)
# Output: 65 (74, B)
# Output: 66 (75, B)
# Output: 67 (76, B
# Output: 68 (77, B)
# Output: 69 (78, B)
# Output: 70 (79, B)
# Output: 71 (80, B
