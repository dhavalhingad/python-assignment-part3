# Product Explorer & Error-Resilient Logger (Part 3)

## Overview

This project is part of my Python assignment. In this task, I worked on file handling, API integration, and exception handling. The goal was to build a small system that can fetch product data from an API, handle errors properly, and store results in files.

---

## What I Implemented

### Task 1 — File Handling

* Created a file named `python_notes.txt`
* Wrote 5 basic Python concepts into the file
* Appended 2 additional topics
* Read the file line by line with numbering
* Counted total lines
* Added keyword search functionality

---

### Task 2 — API Integration

* Used the DummyJSON API to fetch product data
* Displayed 20 products in a table format
* Filtered products with rating ≥ 4.5
* Sorted them by price (descending)
* Fetched laptop category separately
* Sent a POST request to simulate adding a product

---

### Task 3 — Exception Handling

* Implemented a safe division function to handle errors
* Created a file reader that handles missing files
* Used try-except blocks for API requests
* Handled:

  * Connection errors
  * Timeout errors
  * Unexpected errors

---

### Task 4 — Error Logging

* Created `error_log.txt` file
* Logged errors with timestamps
* Stored:

  * Connection errors
  * HTTP errors (like 404)
* Displayed log content at the end of execution

---

## Files in this Repository

* `part3_api_files.py` / `.ipynb` → Main code file
* `python_notes.txt` → Generated file with notes
* `error_log.txt` → Generated file with logged errors
* `README.md` → Project description

---

## How to Run

1. Install required library:
   pip install requests

2. Run the Python file or notebook

3. Provide input when asked (for keyword search or product lookup)

---

## Learnings

* Learned how to work with file read/write operations
* Understood how APIs work using requests library
* Practiced exception handling in real scenarios
* Learned how to log errors in a structured way

---

