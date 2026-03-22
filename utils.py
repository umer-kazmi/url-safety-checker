import re
import urllib.parse
import requests
import os

# Function to check if URL has suspicious patterns using "re" library
def check_suspicious_patterns(url):
    # Common suspicious patterns found in malicious URLs
    patterns = [
        r"@.*", # Contains @ symbol (often used to obscure the real domain)
        r"http://.*http://", # Multiple http:// (open redirect)
        r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", # Contains IP address instead of domain name
        r"\.exe$", # Ends with an executable extension
        r"[a-zA-Z0-9]{45,}", # Extremely long strings of random characters
    ]
    
    for pattern in patterns:
        if re.search(pattern, url):
            return True, "Found suspicious pattern (e.g., hidden symbols, IP address, or too long)"
            
    return False, "No suspicious patterns found"

# Function to parse URL and get the domain using "urllib.parse"
def get_domain(url):
    try:
        # Break down the URL
        parsed = urllib.parse.urlparse(url)
        
        # If the user didn't type http:// or https://, urlparse might read it wrong.
        # So we try adding a fake http:// just to read the domain properly.
        if not parsed.netloc:
            parsed = urllib.parse.urlparse("http://" + url)
            
        return parsed.netloc # returns the domain part, like google.com
    except Exception:
        return ""

# Function to check if domain is in a custom text file blacklist
def check_blacklist(domain, blacklist_file="blacklist.txt"):
    # If there is no blacklist file, we just skip this check
    if not os.path.exists(blacklist_file):
        return False, "Blacklist file not found (skipped)"
        
    try:
        with open(blacklist_file, 'r') as file:
            bad_sites = file.readlines()
            for bad_website in bad_sites:
                bad_website = bad_website.strip()
                # If the domain contains a known bad website name
                if bad_website and bad_website in domain:
                    return True, f"Domain is in the blacklist!"
    except Exception as e:
        return False, f"Could not read blacklist: {e}"
        
    return False, "Domain is not in the blacklist"

# Function to check if a website is reachable using "requests"
def check_reachability(url):
    # Ensure URL starts with http or https so the request works
    if not url.startswith("http://") and not url.startswith("https://"):
        url = "http://" + url
        
    try:
        # Try to visit the website with a 5-second timeout
        # We use a browser-like User-Agent so websites don't block our script thinking it's a bot
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, timeout=5, headers=headers)
        
        # If status code is 200 (OK) or similar, it's reachable
        if response.status_code < 400:
            return True, f"Site is reachable (Status code: {response.status_code})"
        else:
            return False, f"Site returned a warning/error (Status code: {response.status_code})"
            
    except requests.exceptions.Timeout:
        return False, "Connection timed out. Site took too long to respond."
    except requests.exceptions.TooManyRedirects:
        return False, "Site has too many redirects."
    except requests.exceptions.RequestException:
        return False, "Could not connect to the website or it doesn't exist."
