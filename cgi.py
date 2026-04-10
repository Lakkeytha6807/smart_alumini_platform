# Temporary fix for Python 3.13

from urllib.parse import parse_qs

def parse(fp=None, environ=None, keep_blank_values=0):
    return {}

def parse_header(line):
    return line, {}