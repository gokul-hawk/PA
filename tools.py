import os
import psutil
import platform
import datetime

def get_current_time():
    """Get the current system time."""
    now = datetime.datetime.now()
    return now.strftime("%I:%M %p")

def open_path(path):
    """Open a file or folder path."""
    try:
        if os.path.exists(path):
            os.startfile(path)
            return f"Opened {path}"
        else:
            return f"Path not found: {path}"
    except Exception as e:
        return f"Error opening path: {e}"

def create_file(filename, content):
    """Create a text file with given content."""
    try:
        with open(filename, 'w') as f:
            f.write(content)
        print("File created successfully.")
        return f"Created file {filename}"
    except Exception as e:
        return f"Error creating file: {e}"

def get_system_info():
    """Get information about the system."""
    try:
        uname = platform.uname()
        mem = psutil.virtual_memory()
        
        info = f"""
        System: {uname.system}
        Node Name: {uname.node}
        Release: {uname.release}
        Version: {uname.version}
        Machine: {uname.machine}
        Processor: {uname.processor}
        Total RAM: {round(mem.total / (1024**3), 2)} GB
        Available RAM: {round(mem.available / (1024**3), 2)} GB
        """
        return info
    except Exception as e:
        return f"Error retrieving system info: {e}"

def answer_general_question(question):
    """
    This tool is used when the user asks a general knowledge question that does not require 
    system access (time, files, system info). 
    It signals that the agent should answer the question using its internal knowledge.
    """
    return f"INTERNAL_KNOWLEDGE_QUERY: {question}"

if __name__ == "__main__":
    print(get_current_time())
    print(get_system_info())
