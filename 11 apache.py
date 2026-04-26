import re

# Sample Apache log entry
log = '127.0.0.1 - - [30/Mar/2026:10:15:30] "GET /index.html HTTP/1.1" 200 1024'

# Regular expression pattern
pattern = r'(\d+\.\d+\.\d+\.\d+).*\[(.*?)\].*"(\w+)\s(.*?)\sHTTP.*"\s(\d+)\s(\d+)'

match = re.search(pattern, log)

if match:
    ip = match.group(1)
    date = match.group(2)
    method = match.group(3)
    page = match.group(4)
    status = match.group(5)
    size = match.group(6)

    print("IP Address:", ip)
    print("Date:", date)
    print("Method:", method)
    print("Page:", page)
    print("Status Code:", status)
    print("Size:", size)
