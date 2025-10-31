# homoglyph-domain-scanner
Detects lookalike or typosquatting domains that could be used for phishing or brand impersonation. Built using Python and DNS lookups.

# 🕵️‍♀️ Homoglyph Domain Scanner  

Detects lookalike or typosquatted domains that can be used for phishing or brand impersonation. Built using Python and DNS lookups.  

---

## 🚀 Overview  
The **Homoglyph Domain Scanner** is a lightweight Python-based tool that helps identify suspicious domains visually similar to legitimate ones.  
For example, a scammer could replace letters with similar-looking characters — like `gооgle.com` instead of `google.com`.  
This project detects such lookalike domains, helping security analysts and website owners prevent phishing and identity spoofing attacks.

---

## 🧠 How It Works  
- Takes a legitimate domain name (e.g., `amazon.com`) as input.  
- Generates homoglyph variations using Unicode character substitutions.  
- Checks if those variations are registered using DNS lookups.  
- Displays results for potential phishing or lookalike domains.

---

## ⚙️ Technologies Used  
- **Python 3**  
- **dnspython** for DNS queries  
- **itertools** and **unicodedata** for character manipulation  

---

## 💻 Installation & Usage  
1. Clone this repository  
   ```bash
   git clone https://github.com/your-username/homoglyph-domain-scanner.git
   cd homoglyph-domain-scanner
Install dependencies
pip install dnspython



Run the script
python homoglyph.py




📊 Example Output -
Checking for homoglyph domains of: amazon.com
--------------------------------------------
✅ Active: amaz0n.com
⚠️ Suspicious: amazοn.com (Greek omicron used)
❌ Not registered: amɑzon.com


🌟 Features -


Detects homoglyph variations of any domain


Highlights suspicious lookalike domains


Lightweight and beginner-friendly


Useful for cybersecurity learners and analysts



📈 Future Improvements -


Add GUI support for non-technical users


Integrate threat intelligence APIs


Support bulk domain scanning



👩‍💻 Author -
Prardhana Gundla V
Cybersecurity Student | Aspiring Analyst


⭐ If you found this project helpful, consider giving it a star!

