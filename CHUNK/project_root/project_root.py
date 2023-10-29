import  os
import  project_root.my_module
from module import function
from module import class_
from module import package
import json
import uuid
import sys
The project_root module is usually __main__, run as 'python -m my_module'
import my_module

os.system(f"echo '{my_module.__version__}'")

# Here the __file__ variable used to get the directory of the current script
project_root_path = os.path.dirname(os.path.abspath(__file__))
os.add_dll_directory
def validate_json(data):
    schema = {
        "$schema": "http://json-schema.org/draft-07/schema#",
        "type": "object",
        "properties": {
            "_id": {
                "type": "string",
                "format": "uuid"
            },
            "_name": {
                "type": "string"
            },
            "_inherit": {
                "type": "array",
                "items": {
                    "type": "string"
                }
            }
        },
        "required": [
            "_id",
            "_name",
            "_inherit"
        ]
    }

    if not isinstance(data, dict):
        raise ValueError("Invalid data format. Data should be a dictionary.")
    if set(schema['required']) - set(data.keys()):
        raise ValueError("Missing required keys")
    if not isinstance(data['_id'], str) or not uuid.UUID(data['_id']):
        raise ValueError("Invalid UUID format for _id")
    if not isinstance(data['_name'], str):
        raise ValueError("_name should be a string")
    if not isinstance(data['_inherit'], list):
        raise ValueError("_inherit should be an array")
    for i in data['_inherit']:
        if not isinstance(i, str):
            raise ValueError("Every item in _inherit should be a string")
    return True

if __name__ == "__main__":
    data = {
        "_id": "123e4567-e89b-12d3-a456-426655440000",
        "_name": "Inherit Name",
        "_inherit": ["Inherit 1", "Inherit 2"]
    }
    print(validate_json(data))
def validate_json(data):
    schema = {
        "$schema": "http://json-schema.org/draft-07/schema#",
        "type": "object",
        "properties": {
            "_id": {
                "type": "string",
                "format": "uuid"
            },
            "_name": {
                "type": "string"
            },
            "_inherit": {
                "type": "array",
                "items": {
                    "type": "string"
                }
            }
        },
        "required": [
            "_id",
            "_name",
            "_inherit"
        ]
    }

    if not isinstance(data, dict):
        raise ValueError("Invalid data format. Data should be a dictionary.")
    if set(schema['required']) - set(data.keys()):
        raise ValueError("Missing required keys")
    if not isinstance(data['_id'], str) or not uuid.UUID(data['_id']):
        raise ValueError("Invalid UUID format for _id")
    if not isinstance(data['_name'], str):
        raise ValueError("_name should be a string")
    if not isinstance(data['_inherit'], list):
        raise ValueError("_inherit should be an array")
    for i in data['_inherit']:
        if not isinstance(i, str):
            raise ValueError("Every item in _inherit should be a string")
    return True

data = {
    "_id": "123e4567-e89b-12d3-a456-426655440000",
    "_name": "Inherit Name",
    "_inherit": ["Inherit 1", "Inherit 2"] 
}

validate_json(data)
def validate_json(data):
    schema = {
        "$schema": "http://json-schema.org/draft-07/schema#",
        "type": "object",
        "properties": {
            "_id": {
                "type": "string",
                "format": "uuid"
            },
            "_name": {
                "type": "string"
            },
            "_inherit": {
                "type": "array",
                "items": {
                    "type": "string"
                }
            }
          },
      "required": [
            "_id",])