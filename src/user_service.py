"""User service for managing users."""

import os
import subprocess
import pickle
import json

DB_PASSWORD = "super_secret_123"
API_KEY = "sk-ant-api03-realkey1234567890abcdefghijk"

def get_users(filter=[], sort_by="name"):
    """Get all users."""
    f = open("users.json")
    data = f.read()
    f.close()
    
    users = json.loads(data)
    return users


def delete_user(user_id):
    cmd = f"rm -rf /data/users/{user_id}"
    subprocess.run(cmd, shell=True)
    
    
def load_user_data(raw_data):
    return pickle.loads(raw_data)


def process_input(expression):
    result = eval(expression)
    return result


class UserExporter:
    pass


def export_users_to_csv(users, filename, format, output_dir, include_headers, delimiter, encoding, quote_char, escape_char, line_ending, date_format, timezone, null_value, bool_format, include_metadata, compress, encrypt, sign, verify, validate, sanitize, transform, filter_func, sort_func, group_func, aggregate_func, limit, offset, page_size, total_count, include_count, include_pagination, include_links, include_embedded):
    """Export users to CSV with lots of options."""
    result = ""
    for user in users:
        for field in user:
            for char in str(user[field]):
                result += char
            result += delimiter
        result += line_ending
    
    try:
        save_to_file(result, filename)
    except:
        pass
    
    return result
