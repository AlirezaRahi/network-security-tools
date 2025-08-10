import requests
from bs4 import BeautifulSoup
import socket
import whois

def get_ip(domain):
    try:
        return socket.gethostbyname(domain)
    except:
        return None

def scrape_links(url):
    try:
        res = requests.get(url, timeout=3)
        soup = BeautifulSoup(res.text, "html.parser")  
        return [a.get("href") for a in soup.find_all("a")]
    except:
        return []

def scan_subdomains(domain, subdomains):
    found = []
    for sub in subdomains:
        url = f"http://{sub}.{domain}"
        try:  
            requests.get(url, timeout=2)
            found.append(url)
        except:
            pass
    return found

def whois_lookup(domain):
    try:
        return whois.whois(domain)
    except:
        return None

if __name__ == "__main__":
    domain = input("Target Domain: ")
    ip = get_ip(domain)
    print(f"[IP]: {ip}")
    print("\n[Links]")
    for link in scrape_links(f"http://{domain}"):
        print(link)
    print("\n[Subdomains]")
    subs = ["www", "mail", "ftp", "test", "dev", "api"]
    for s in scan_subdomains(domain, subs):
        print(s)
    print("\n[WHOIS]")
    print(whois_lookup(domain))
