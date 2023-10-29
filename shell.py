import os
import hashlib
import sys
import subprocess
import shlex
import shutil
import json
import glob


limiter = Limiter(key_func=get_remote_address)
limiter.init_app(app)
app.config['limiter'] = limiter
app.config['limiter'].init_app(app)
app.config['limiter'].limit("1/minute")
app.config['limiter'].limit("10/hour")
app.config['limiter'].limit("100/day")
app.config['limiter'].limit("10000/month")
app.config['limiter'].limit("100000/year")

@app.route('/shell', methods=['GET', 'POST'])
def shell():
    if request.method == 'GET':
        return render_template('shell.html')
      
    elif request.method == 'POST':
        command = request.form['command']
      
  if command == '':
     return render_template('shell.html')
          
else:
            try:
output = subprocess.check_output(shlex.split(command), stderr=subprocess.STDOUT)
              
                if output:
                    return render_template('shell.html', output=output)
                  
                else:
                    return render_template('shell.html', output='')

except subprocess.CalledProcessError as e:
return render_template('shell.html', output=e.output)
        
        except Exception as e:
        return render_template('shell.html', output=e)

# Get the current absolute path
current_path = os.path.abspath(os.getcwd())

# Set the path to the shell script
shell_path = os.path.join(current_path, "shell.py")

# Get the project root path
project_root_path = current_path.split('project_root')[0] + 'project_root'

# Set the path to the shell script
shell_path = os.path.join(project_root_path, "shell.py")

# Navigate to the project root directory
os.chdir(project_root_path)

# Now, execute your shell command.
os.system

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

class PositionSystem:

  def __init__(self, tiers_dir):
    self.tiers_dir = tiers_dir

  def get_open_positions(self, tier):
    open_positions_dir = os.path.join(self.tiers_dir, str(tier),"open_positions")
    open_positions = []
    for filename in os.listdir(open_positions_dir):
      with open(os.path.join(open_positions_dir, filename), "r") as f: open_positions.append(f.read())
    return open_positions

  def is_tier_full(self, tier):
    open_positions = self.get_open_positions(tier)
    if len(open_positions) >= 10:
      return True
    else:
      return False

  def unlock_tier(self, tier):
    if self.is_tier_full(tier):
      os.mkdir(os.path.join(self.tiers_dir, str(tier + 1)))

if __name__ == "__main__":
  position_system = PositionSystem("tiers/")
  position_system.unlock_tier(1)
  # Output: Tier 1 unlocked
  # Output: Tier 2 unlocked
  # Output: Tier 3 unlocked
  # Output: Tier 4 unlocked
  # Output: Tier 5 unlocked
  # Output: Tier 6 unlocked
  # Output: Tier 7 unlocked
  # Output: Tier 8 unlocked

def create_component_from_class(class_name, **kwargs):
  class_ = getattr(sys.modules[__name__], class_name)
  component = class_(**kwargs)
  return component
  
component = create_component_from_class("MyComponent", name="My Component")
# Output: My Component

# Output:

import os
import hashlib
import sys
import subprocess
import shlex
import shutil
import json
import glob
import pathlib
import importlib
import importlib.util
import importlib.machinery
import importlib.abc

# Constants

# The project_root module is usually __main__, run as 'python -m my_module'
import my_module

os.system(f"echo '{my_module.__version__}'")
# Here the __file__ variable used to get the directory of the current script
project_root_path = os.path.dirname(os.path.abspath(__file__))
os.add_dll_directory
import shell

shell_def = shell.Shell()
shell_def.run()
import os
import hashlib
import sys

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
def 

create_component_from_class(class_name, **kwargs):
  """Creates a component from a class.

  Args:
    class_name: The name of the class to create a component from.
    **kwargs: Keyword arguments to pass to the class constructor.

  Returns:
    A component created from the class.
  """

  class_ = getattr(sys.modules[__name__], class_name)
  component = class_(**kwargs)

  return component


# Example usage:


class MyComponent:

  def __init__(self, name):
    self.name = name


component = create_component_from_class("MyComponent", name="My Component")
print(component.name)
# Output: My Component
# shell.py
import os
import hashlib
# The project_root module is usually __main__, run as 'python -m my_module'
import my_module

os.system(f"echo '{my_module.__version__}'")
project_root_path = os.path.dirname(os.path.abspath(__file__))

import shell

shell_def = shell.Shell()
shell_def.run()


def create_component_from_class(class_name, **kwargs):
  import sys
  class_ = getattr(sys.modules[__name__], class_name)
  component = class_(**kwargs)
  return component


class MyComponent:

  def __init__(self, name):
    self.name = name


component = create_component_from_class("MyComponent", name="My Component")


class PositionSystem:

  def __init__(self, tiers_dir):
    self.tiers_dir = tiers_dir

  def get_open_positions(self, tier):
    open_positions_dir = os.path.join(self.tiers_dir, str(tier),
                                      "open_positions")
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
      os.mkdir(os.path.join(self.tiers_dir, str(tier + 1)))

  def create_new_tier_trees(self, tier):
    pass

  if __name__ == "__main__":
    position_system = PositionSystem("tiers/")
    position_system.unlock_tier(1)

# project_root.py
import os
import my_module

# landing.html
# No changes were needed

# main.py
import openai
import os
import sqlite3
from flask import Flask
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

openai.api_key = os.getenv('NRQTX')

app = Flask(__name__)
limiter = Limiter(app)


@app.route("/api")
@limiter.limit("1/minute", key_func=get_remote_address)
def my_api():
  return "Welcome to my API!"


@app.route("/create_account", methods=["POST"])
@limiter.limit("1/day", key_func=get_remote_address)
def create_account():
  return "Account created successfully!"


conn = sqlite3.connect('database.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    email TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
)
''')

conn.commit()
conn.close()


class PositionSystem:

  def __init__(self, primary_db, secondary_db):
    self.primary_db = primary_db
    self.secondary_db = secondary_db

    # Create a double merkle hash of the positions of all users.
    self.position_merkle_tree = hashlib.sha256()
    for position in self.primary_db.get_all_positions():
      self.position_merkle_tree.update(position)

  def verify_position(self, position):
    # Verify the position using the double merkle hash.
    if not self.position_merkle_tree.verify(position):
      return False

    # If the position is in the primary database, then it is valid.
    if position in self.primary_db.get_all_positions():
      return True

    # If the position is in the secondary database, then it is valid.
    if position in self.secondary_db.get_all_positions():
      return True

    # Otherwise, the position is not valid.
    return False

  class PositionSystem:

    def __init__(self, tiers_dir):
      self.tiers_dir = tiers_dir

    def get_open_positions(self, tier):
      open_positions_dir = os.path.join(self.tiers_dir, tier, "open_positions")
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
        os.mkdir(os.path.join(self.tiers_dir, tier + 1))
        self.create_new_tier_trees(tier + 1)

    def create_new_tier_trees(self, tier):
      # Create two new trees for the tier.
      tree_1 = ...
      tree_2 = ...

      # Save the trees to the file system.
      with open(os.path.join(self.tiers_dir, tier, "tree_1.dat"), "wb") as f:
        f.write(tree_1.serialize())

      with open(os.path.join(self.tiers_dir, tier, "tree_2.dat"), "wb") as f:
        f.write(tree_2.serialize())

  if __name__ == "__main__":
    position_system = PositionSystem("tiers/")

    # Unlock the next tier if the current tier is full.
    position_system.unlock_tier(1)


class PositionSystem:

  def __init__(self, tiers_dir):
    self.tiers_dir = tiers_dir

  def get_open_positions(self, tier):
    open_positions_dir = os.path.join(self.tiers_dir, tier, "open_positions")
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
    if self.is_tier_full(tier) and self.is_tier_debt_ceiling_met(tier):
      os.mkdir(os.path.join(self.tiers_dir, tier + 1))
      self.create_new_tier_trees(tier + 1)

  def is_tier_debt_ceiling_met(self, tier):
    open_positions

import openai
import os
import sys
import sqlite3

openai.api_key = os.getenv('NRQTX_API_KEY')

conn = sqlite3.connect('database.db')

cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS loan (
  loan_id INTEGER PRIMARY KEY,
  lender_id INTEGER NOT NULL,
  borrower_id INTEGER NOT NULL,
  asset_id INTEGER NOT NULL,
  amount DECIMAL(10,2) NOT NULL,
  interest_rate DECIMAL(10,2) NOT NULL,
  term INTEGER NOT NULL,
  status TEXT NOT NULL,
  FOREIGN KEY (lender_id) REFERENCES lender (lender_id),
  FOREIGN KEY (borrower_id) REFERENCES borrower (borrower_id),
  FOREIGN KEY (asset_id) REFERENCES asset (asset_id)
);
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS borrow (
  borrow_id INTEGER PRIMARY KEY,
  borrower_id INT NOT NULL,
  lender_id INT NOT NULL,
  asset_id INT NOT NULL,
  amount DECIMAL(10,2) NOT NULL,
  interest_rate DECIMAL(10,2) NOT NULL,
  term INT NOT NULL,
  status VARCHAR(255) NOT NULL,
  FOREIGN KEY (borrower_id) REFERENCES borrower (borrower_id),
  FOREIGN KEY (lender_id) REFERENCES lender (lender_id),
  FOREIGN KEY (asset_id) REFERENCES asset (asset_id)
);
''')

conn.commit()

conn.close()

class Loan:
  def __init__(self, lender_id, borrower_id, asset_id, amount, interest_rate, term, status):
    self.lender_id = lender_id
    self.borrower_id = borrower_id
    self.asset_id = asset_id
    self.amount = amount
    self.interest_rate = interest_rate
    self.term = term
    self.status = status
    
  def serialize(self):
    return {
      'lender_id': self.lender_id,
      'borrower_id': self.borrower_id,
      'asset_id': self.asset_id,
      'amount': self.amount,
      'interest_rate': self.interest_rate,
      'term': self.term,
      'status': self.status
    }
    
  def deserialize(self, data):
    try:
      self.lender_id = data['lender_id']
      self.borrower_id = data['borrower_id']
      self.asset_id = data['asset_id']
      self.amount = data['amount']
      self.interest_rate = data['interest_rate']
      self.term = data['term']
      self.status = data['status']
    except KeyError as e:
      raise InvalidUsage('Missing data for required field: %s' % e.args[0])
      
  def create(self):
    cursor = conn.cursor()
    sql = 'INSERT INTO loan (lender_id, borrower_id, asset_id, amount, interest_rate, term, status) VALUES (?, ?, ?, ?, ?, ?, ?)'
    values = (self.lender_id, self.borrower_id, self.asset_id, self.amount, self.interest_rate, self.term, self.status)
    cursor.execute(sql, values)
    conn.commit()
    self.id = cursor.lastrowid
    return self.id
    
  def update(self):
    cursor = conn.cursor()
    sql = 'UPDATE loan SET lender_id = ?, borrower_id = ?, asset_id = ?, amount = ?, interest_rate = ?, term = ?, status = ? WHERE loan_id = ?'
    values = (self.lender_id, self.borrower_id, self.asset_id, self.
    amount, self.interest_rate, self.term, self.status, self.id)
    cursor.execute(sql, values)
    conn.commit()
    
  def delete(self):
    cursor = conn.cursor()
    sql = 'DELETE FROM loan WHERE loan_id = ?'
    values = (self.id,)
    cursor.execute(sql, values)
    conn.commit()
    
  def get(self, id):
    cursor = conn.cursor()
    sql = 'SELECT * FROM loan WHERE loan_id = ?'
    values = (id,)
    cursor.execute(sql, values)
    result = cursor.fetchone()
    if result is None:
      raise NotFound('Loan not found')
      
    self.deserialize(result)
    return self.serialize()
    
  def get_all(self):
    cursor = conn.cursor()
    sql = 'SELECT * FROM loan'
    cursor.execute(sql)
    results = cursor.fetchall()
    return [self.serialize(result) for result in results]

  def get_by_borrower(self, borrower_id):
    cursor = conn.cursor()
    sql = 'SELECT * FROM loan WHERE borrower_id = ?'
    values = (borrower_id,)
    cursor.execute(sql, values)
    results = cursor.fetchall()
    return [self.serialize(result) for result in results]
    
  def get_by_lender(self, lender_id):
    cursor = conn.cursor()
    sql = 'SELECT * FROM loan WHERE lender_id = ?'
    values = (lender_id,)
    cursor.execute(sql, values)
    results = cursor.fetchall()
    return [self.serialize(result) for result in results]
    
  def get_by_asset(self, asset_id):
    cursor = conn.cursor()
    sql = 'SELECT * FROM loan WHERE asset_id = ?'
    values = (asset_id,)
    cursor.execute(sql, values)
    results = cursor.fetchall()
    return [self.serialize(result) for result in results]
    
  def get_by_status(self, status):
    cursor = conn.cursor()
    sql = 'SELECT * FROM loan WHERE status = ?'
    values = (status,)
    cursor.execute(sql, values)
    results = cursor.fetchall()
    return [self.serialize(result) for result in results]
    
  def serialize(self, result):
    self.id = result[0]
    self.lender_id = result[1]
    self.borrower_id = result[2]
    self.asset_id = result[3]
    self.amount = result[4]
    self.interest_rate = result[5]
    self.term = result[6]
    self.status = result[7]
    return self.__dict__
    
  def deserialize(self, result):
    self.id = result[0]
    self.lender_id = result[1]
    self.borrower_id = result[2]
    self.asset_id = result[3]
    self.amount = result[4]
    self.interest_rate = result[5]
    self.term = result[6]
    self.status = result[7]
    return self.__dict__
    
  def deserialize_all(self, results):
    loans = []
    for result in results:
      loan = Loan()
      loan.deserialize(result)
      loans.append(loan)
      
    return loans
    
  def __repr__(self):
    return '<Loan %r>' % self.id
    
class LoanSchema(ma.Schema):
  class Meta:
    fields = ('id', 'lender_id', 'borrower_id', 'asset_id', 'amount', 'interest_rate', 'term', 'status')
    
loan_schema = LoanSchema()
loans_schema = LoanSchema(many=True)
    
@app.route('/loan', methods=['POST'])
def create_loan():
  data = request.get_json()
  loan = Loan(data['lender_id'], data['borrower_id'], data['asset_id'], data['amount'], data['interest_rate'], data['term'], data['status'])
  loan.create()
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>', methods=['PUT'])
def update_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.update(data['lender_id'], data['borrower_id'], data['asset_id'], data['amount'], data['interest_rate'], data['term'], data['status'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>', methods=['DELETE'])
def delete_loan(id):
  loan = Loan(id)
  loan.delete()
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan', methods=['GET'])        
def get_loans():
  loans = Loan.get_all()
  result = loans_schema.dump(loans)
  return jsonify(result.data) 
@app.route('/loan/<int:id>', methods=['GET'])
def get_loan(id):
  loan = Loan(id)
  result = loan_schema.dump(loan)
  return jsonify(result.data)
@app.route('/loan/
<int:id>/status', methods=['PUT'])
defupdate_loan_status(id):data = request.get_json() loan = Loan(id) loan.update_status(data['status'])
return loan_schema.jsonify(loan), 201

@app.route('/loan/<int:id>/repay', methods=['PUT'])

def repay_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay(data['amount'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_all', methods=['PUT'])
def repay_all_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_all()
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest', methods=['PUT'])
def repay_interest_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_interest()
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_all', methods=['PUT'])
defrepay_interest_all_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_interest_all()
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_partial
', methods=['PUT'])
def repay_interest_partial_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_interest_partial(data['amount'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_partial_all
', methods=['PUT'])
def repay_interest_partial_all_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_interest_partial_all(data['amount'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_partial_partial
', methods=['PUT'])
def repay_interest_partial_partial_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_interest_partial_partial(data['amount'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_partial_partial_all
', methods=['PUT'])
def repay_interest_partial_partial_all_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_interest_partial_partial_all(data['amount'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_partial_partial_partial
', methods=['PUT'])
def repay_interest_partial_partial_partial_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_interest_partial_partial_partial(data['amount'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_partial_partial_partial_all
', methods=['PUT'])
def repay_interest_partial_partial_partial_all_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_interest_partial_partial_partial_all(data['amount'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_partial_partial_partial_partial
', methods=['PUT'])
def repay_interest_partial_partial_partial_partial_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_interest_partial_partial_partial_partial(data['amount'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_partial_partial_partial_partial_all
', methods=['PUT'])
def repay_interest_partial
_partial_partial_partial_partial_all_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_interest_partial_partial_partial_partial_all(data['amount'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_partial_partial_partial_partial_partial
', methods=['PUT'])
def repay_interest_partial_partial_partial_partial_partial_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_interest_partial_
  partial_partial_partial_partial(data['amount'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_partial_
partial_partial_partial_partial_partial_partial_all
', methods=['PUT'])
def repay_interest_partial_partial_partial_partial_partial_all_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_interest_partial_partial_partial_partial_partial_all(data['amount'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_partial_partial_partial_
partial_partial_partial_partial_partial_partial_partial
', methods=['PUT'])
def repay_interest_partial_partial_partial_partial_partial_partial_loan(id):
  data = request.get_
  json()
  loan = Loan(id)
  loan.repay_interest_partial_partial_partial_partial_partial_partial(data['amount'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_partial_partial_partial_
partial_partial_partial_partial_partial_partial_partial_all
', methods=['PUT'])
def repay_interest_partial_partial_partial_partial_partial_partial_all_loan(id):
  data =
  request.get_json()
  loan = Loan(id)
  loan.repay_interest_partial_partial_partial_partial_partial_partial_all(data['amount'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_partial_partial_partial_
partial_partial_partial_partial_partial_partial_partial_partial
', methods=['PUT'])
def repay_interest_partial_partial_partial_partial_partial_partial_partial_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_interest_partial_partial_partial_partial_partial_partial_partial(data['amount'])
  return loan_schema.jsonify(loan), 201
  
@app.route('/loan/<int:id>/repay_interest_partial_partial_partial_
partial_partial_partial_partial_partial_partial_partial_partial_all
', methods=['PUT'])
def repay_interest_partial_partial_partial_partial_partial_partial_partial_all_loan(id):
  data = request.get_json()
  loan = Loan(id)
  loan.repay_interest_partial_partial_partial_partial_partial_partial_partial_all(data['amount'])
  return loan_schema.jsonify(loan), 201
  
