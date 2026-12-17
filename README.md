```text
 ____  _     _     _     _               ____ _               _             
|  _ \| |__ (_)___| |__ (_)_ __   __ _  / ___| |__   ___  ___| | _____ _ __ 
| |_) | '_ \| / __| '_ \| | '_ \ / _` || |   | '_ \ / _ \/ __| |/ / _ \ '__|
|  __/| | | | \__ \ | | | | | | | (_| || |___| | | |  __/ (__|   <  __/ |   
|_|   |_| |_|_|___/_| |_|_|_| |_|\__, | \____|_| |_|\___|\___|_|\_\___|_|   
                                 |___/                                        
```

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/web-Flask-000000?style=flat&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Focus](https://img.shields.io/badge/checks-URL%20%7C%20Email%20Heuristics-8B5CF6?style=flat)](#how-it-works)
[![Repo](https://img.shields.io/badge/GitHub-SmokeSlickz%2Fphishing--checker-4457E8?style=flat&logo=github)](https://github.com/SmokeSlickz/phishing-checker/blob/main/phishing.py)

> A lightweight Flask web app and Python script that checks submitted URLs and email addresses against basic phishing heuristics, returning results through a simple HTML form and result view.

## How it works

`phishing.py` combines heuristic checks with a Flask web interface:

- **URL check (`is_suspicious_url`):** Flags URLs if they contain any keyword in `SUSPICIOUS_KEYWORDS` (`login`, `verify`, `update`, `account`, `secure`, `confirm`), exceed 75 characters, do not start with `https://`, match an IPv4 pattern (`\d+\.\d+\.\d+\.\d+`), or have fewer than one dot in `urlparse(url).netloc`.
- **Email check (`is_suspicious_email`):** Extracts the domain after `@`, flags domains listed in `suspicious_domains` (`gmail.com`, `yahoo.com`, `hotmail.com`), and checks basic `[^@]+@[^@]+\.[^@]+` formatting.
- **Flask routes & templates:**
  - `GET /` renders `templates/index.html` with `url` and `email` inputs.
  - `POST /check` evaluates both inputs and renders `templates/result.html` with `url_result` and `email_result`.

## Quick Start

Install `Flask` and run the application:

```bash
git clone [https://github.com/SmokeSlickz/phishing-checker.git](https://github.com/SmokeSlickz/phishing-checker.git)
cd phishing-checker
pip install flask
python phishing.py
```

Open `http://127.0.0.1:5000/` in a browser to enter a URL and email address.

## Usage

1. Navigate to `/` (`index.html`).
2. Enter a target **URL** and **Email**, then click **Check**.
3. View `Is the URL suspicious?` and `Is the email suspicious?` on `/check` (`result.html`), or use **Go back** to test another pair.

## Honest Limitations

- **Basic heuristics only:** Static keyword lists, URL length/HTTPS checks, and domain lists can flag benign pages/emails (false positives) or miss sophisticated phishing infrastructure and lookalike domains (false negatives).
- **Hardcoded template path & debug mode:** `phishing.py` currently specifies a local Windows `template_folder` path and runs with `debug=True`; update `template_folder` (for example to `"templates"` relative to the script) and disable debug mode outside local development.
- **No external threat lookups:** Does not perform reputation lookups, link sandboxing, header/SPF/DKIM inspection, or content analysis.

## Project Layout

```text
phishing-checker/
├── phishing.py
└── templates/
    ├── index.html
    └── result.html
```

## Source

Browse the files in [`phishing-checker`](https://github.com/SmokeSlickz/phishing-checker/blob/main/phishing.py), [`index.html`](https://github.com/SmokeSlickz/phishing-checker/blob/main/templates/index.html), and [`result.html`](https://github.com/SmokeSlickz/phishing-checker/blob/main/templates/result.html).
