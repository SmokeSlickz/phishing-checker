# Imports
import re
from urllib.parse import urlparse
from flask import Flask, request, render_template

# Define Suspicious Words & Domains
SUSPICIOUS_KEYWORDS = ['login', 'verify', 'update', 'account', 'secure', 'confirm']
suspicious_domains = ['gmail.com', 'yahoo.com', 'hotmail.com']  

# Functions
# URL Check
def is_suspicious_url(url):
    # Word Check
    if any(keyword in url for keyword in SUSPICIOUS_KEYWORDS):
        return True
    
    # Length Check
    if len(url) > 75:
        return True
    
    # HTTPS Check
    if not url.startswith('https://'):
        return True
    
    # IP Check
    if re.search(r'\d+\.\d+\.\d+\.\d+', url):
        return True
    
    # Domain Check
    domain = urlparse(url).netloc
    if domain.count('.') < 1: 
        return True
    
    return False

# E-Mail Check
def is_suspicious_email(email):
    # Domain Check
    domain = email.split('@')[-1]
    
    if domain in suspicious_domains:
        return True
    
    # Format Check
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return True
    
    return False

# Input
url = "http://myspace.com/login"
email = "user@gmail.com"

# Output
print(f"Is the URL suspicious? {is_suspicious_url(url)}")
print(f"Is the email suspicious? {is_suspicious_email(email)}")

# UI - Dev Host
app = Flask(__name__, template_folder=r'C:\Users\shibi\OneDrive\Documents\projects\Phishing\templates')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    url = request.form['url']
    email = request.form['email']
    
    url_result = is_suspicious_url(url)
    email_result = is_suspicious_email(email)
    
    return render_template('result.html', url_result=url_result, email_result=email_result)

if __name__ == '__main__':
    app.run(debug=True)