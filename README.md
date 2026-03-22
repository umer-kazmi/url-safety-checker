# URL Safety Checker

A simple Python tool that checks if a website link (URL) is safe or potentially tricky.

## Features
This tool runs three checks on any URL you provide:
1. **Suspicious Patterns**: It checks for hidden symbols or weird text in the link (like an IP address or an `@` symbol) using the `re` (Regular Expressions) library.
2. **Blacklist Check**: It extracts the main website name using `urllib.parse` and checks if it matches any bad sites listed in your custom `blacklist.txt` file.
3. **Site Reachability**: It connects to the internet to see if the website is actually online and working correctly using the `requests` library.

## Folder Structure
- `checker.py` - The main program you can run.
- `utils.py` - Helper code that does all the checking behind the scenes.
- `blacklist.txt` - A simple text file where you can list bad websites.
- `README.md` - Start here! This is the instructions you are reading.

## How to Set It Up
1. Make sure Python is installed on your computer.
2. You need to install the `requests` library so it can check if the site is online. Open your terminal or command prompt and type:
   ```bash
   pip install requests
   ```

## How to Use It
1. Open your terminal (or command prompt).
2. Go to the folder where this project is saved.
3. Run the following command:
   ```bash
   python checker.py
   ```
4. Follow the prompt to type in any URL you want to check!

## Remarks
- The blacklist check is completely optional! If you want, you can keep adding tricky website names to `blacklist.txt`.
- Even if this tool says a site is "Likely Safe," you should always use your best judgment. Avoid entering passwords on websites you do not trust.
