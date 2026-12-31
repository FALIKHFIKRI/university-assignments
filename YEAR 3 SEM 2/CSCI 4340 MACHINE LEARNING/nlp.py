import nltk
nltk.download()

from nltk.corpus import brown
brown.words()

import re

ip_regex = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')
datetime_regex = re.compile(r'\[\d{2}/[A-Za-z]{3}/\d{4}:\d{2}:\d{2}:\d{2} [+-]\d{4}\]|\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}')
url_regex = re.compile(r'\bhttps?://[\w.-]+(?:/\S*)?\b')
file_regex = re.compile(r'\b\S+\.(?:zip|exe)\b', re.IGNORECASE)

with open('./log1.dat', 'r', encoding='utf-8') as file:
    log_data = file.read()

ip_addresses = ip_regex.findall(log_data)
datetimes = datetime_regex.findall(log_data)
urls = url_regex.findall(log_data)
files = file_regex.findall(log_data)

print("IP Addresses:", ip_addresses)
print("Datetimes:", datetimes)
print("URLs:", urls)
print("Filenames:", files)