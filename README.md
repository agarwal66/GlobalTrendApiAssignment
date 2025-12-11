# API Integration Internship Assignment

A Python CLI application that fetches data from JSONPlaceholder API and presents it in a structured, filtered manner.

## Features

- Fetches data from `/posts` and `/users` endpoints
- Local caching system to minimize API calls
- List posts with filtering options (by user ID, title content)
- Show detailed view for individual posts
- Comprehensive error handling

## Setup

1. Install Python 3.6+
2. Install dependencies:
   
   pip install -r requirements.txt
   

## Usage

### List posts with filters

# List all posts (default limit 20)
python api_internship.py list

# Filter by user ID
python api_internship.py list --user-id 3

# Filter by title content
python api_internship.py list --title-contains "todo"

# Limit results
python api_internship.py list --limit 5

# Force refresh cache
python api_internship.py list --refresh-cache


### Show post details

python api_internship.py show 10


### Refresh cache
python api_internship.py refresh


## API Endpoints Used

- `https://jsonplaceholder.typicode.com/posts` - Blog posts
- `https://jsonplaceholder.typicode.com/users` - User information

## Filters Implemented

- **user-id**: Filter posts by specific user ID
- **title-contains**: Filter posts whose title contains substring
- **limit**: Limit number of results shown

## Error Handling

Handles network failures, timeouts, invalid JSON responses, and missing/malformed data fields.

## Assumptions

- JSONPlaceholder API is available and stable
- Cache file (`cache.json`) stored in same directory
- Output is CLI-based (no web interface)
<!-- And some more additional readme here below:- -->
# 🌐 Global Trend – API Integration Internship Assignment

This project is a Python-based CLI application that fetches data from a public REST API, caches responses locally, and provides clean, structured output with filtering and detailed views.  
It demonstrates strong API handling, error management, documentation, and code structure as required for the Global Trend API Integration Internship.

---

## 🚀 Features

### ✔ Fetches data from TWO public API endpoints:
- `/posts`
- `/users`

### ✔ Provides CLI commands:
- `list` → list posts with filters  
- `show <id>` → show detailed post by ID  
- `refresh` → re-fetch and rebuild the cache  

### ✔ Filtering options:
- `--user-id <number>`
- `--title-contains <string>`
- `--limit <number>`
- `--refresh-cache`

### ✔ Error Handling:
- Network failures  
- Timeouts  
- Invalid JSON  
- Missing required fields  
- Malformed cache file  

### ✔ Local caching:
- Automatically creates `cache.json` after first fetch  
- Speeds up future runs  

---

## 📂 Project Structure
├── api_internship.py # main CLI script
├── requirements.txt # dependencies
├── README.md # documentation
└── cache.json # auto-generated on first run

yaml
Copy code

---

## 🛠️ Installation & Setup

### 1️⃣ Create and activate virtual environment

**Windows:**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
Mac/Linux:

bash
Copy code
python3 -m venv venv
source venv/bin/activate
2️⃣ Install dependencies
bash
Copy code
pip install -r requirements.txt
▶️ Usage Instructions (CLI Commands)
📌 List all posts
bash
Copy code
python api_internship.py list
📌 List first 5 posts
bash
Copy code
python api_internship.py list --limit 5
📌 Filter by user ID
bash
Copy code
python api_internship.py list --user-id 3
📌 Filter by title substring
bash
Copy code
python api_internship.py list --title-contains sunt
📌 Force refresh cache
bash
Copy code
python api_internship.py refresh
📌 Show detailed view of a post by ID
bash
Copy code
python api_internship.py show 10
🌐 API Endpoints Used
1. /posts
Provides:

id

userId

title

body

2. /users
Used to enrich post with:

username

name

email

📦 Caching Strategy
First run → fetches API & creates cache.json

Later runs → loads from cache

Use --refresh-cache or refresh command to re-fetch fresh data

⚠️ Assumptions
Public API (JSONPlaceholder) returns static JSON data

No authentication needed

Designed for CLI usage

JSON files stored locally in project folder

📈 Possible Improvements
Add unit tests

Add FastAPI/Flask web interface

Use a database instead of JSON caching

Add auto-linting and GitHub CI

📜 License
This project is part of the Global Trend API Integration Internship Assignment.

yaml
Copy code

