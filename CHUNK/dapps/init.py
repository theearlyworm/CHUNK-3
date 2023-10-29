# init.py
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