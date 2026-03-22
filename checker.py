import argparse
from utils import check_suspicious_patterns, get_domain, check_blacklist, check_reachability

def analyze_url(url):
    print(f"\n--- Analyzing URL: {url} ---")
    
    # 1. Break down the URL to find the main part (the domain) using urllib.parse
    domain = get_domain(url)
    
    if not domain:
        print("[-] Invalid URL format. Could not extract domain properly.")
        return
        
    print(f"[*] Main Domain Extracted: {domain}")
        
    # 2. Use regular expressions (re) to check for suspicious patterns
    print("\n[*] Checking for suspicious characters/patterns...")
    is_suspicious, pattern_msg = check_suspicious_patterns(url)
    if is_suspicious:
        print(f"   [!] WARNING: {pattern_msg}")
    else:
        print(f"   [+] Safe: {pattern_msg}")
        
    # 3. Check against our custom local blacklist (blacklist.txt)
    print("\n[*] Checking domain against known bad sites (blacklist)...")
    is_blacklisted, blacklist_msg = check_blacklist(domain)
    if is_blacklisted:
        print(f"   [!] WARNING: {blacklist_msg}")
    else:
        print(f"   [+] Safe: {blacklist_msg}")
        
    # 4. Use the "requests" library to check if the website is actually reachable online
    print("\n[*] Checking if the website is reachable online...")
    is_reachable, reach_msg = check_reachability(url)
    if is_reachable:
        print(f"   [+] Online: {reach_msg}")
    else:
        print(f"   [-] Offline/Error: {reach_msg}")
        
    # Final Safety Summary based on all our checks
    print("\n--- Final Safety Summary ---")
    if is_suspicious or is_blacklisted:
        print("RESULT: [UNSAFE] - Be very careful with this URL! It has red flags.")
    else:
        if not is_reachable:
            print("RESULT: [UNCERTAIN] - No red flags found, but the site isn't reachable right now.")
            print("This could be a typo, or the server is just down. Avoid logging into it.")
        else:
            print("RESULT: [LIKELY SAFE] - The site looks normal and is online.")
            print("Never enter passwords on sites you don't trust, but the tool found nothing wrong.")
    print("----------------------------------\n")

if __name__ == "__main__":
    print("=======================================")
    print("   Welcome to the URL Safety Checker   ")
    print("=======================================")
    print("This tool checks if a website link is safe.")
    
    while True:
        user_input = input("\nEnter a URL to check (or type 'quit' to exit): ").strip()
        
        # Check if the user wants to leave
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Thanks for using the tool! Goodbye.")
            break
            
        # Analyze the URL if the user typed something
        if user_input:
            analyze_url(user_input)
        else:
            print("Please type a valid URL to begin.")
