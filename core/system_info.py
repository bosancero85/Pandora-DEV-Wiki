import psutil
import socket
import requests
from datetime import datetime

def get_local_ip():
    return socket.gethostbyname(socket.gethostname())

def get_public_ip():
    try:
        return requests.get("https://api.ipify.org").text
    except:
        return "N/A"

def get_ram():
    return psutil.virtual_memory().percent

def get_disk():
    return psutil.disk_usage('/').percent

def get_time():
    return datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")