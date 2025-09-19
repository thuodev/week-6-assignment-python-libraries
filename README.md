# Ubuntu-Inspired Image Fetcher 🖼️

**"I am because we are" — Ubuntu**

A Python script that fetches images from the internet and saves them locally, following the principles of Ubuntu: community, respect, sharing, and practicality.

---

## Project Description
This project allows users to download images from any direct image URL and save them in a structured way.  
It emphasizes the **Ubuntu philosophy** by connecting to the wider web (community), handling errors gracefully (respect), and organizing images for future sharing (sharing).

---

## Features
- Prompts the user for an image URL
- Creates a `Fetched_Images` folder if it doesn't exist
- Downloads and saves the image with an appropriate filename
- Handles HTTP and connection errors gracefully
- Organizes images for later sharing

---

## Requirements
- Python 3.x
- `requests` library

Install dependencies with:

```bash
pip install -r requirements.txt
Usage

Activate your virtual environment (if using one):

.\venv\Scripts\activate


Run the script:

python fetch_image.py


Enter a direct image URL, for example:

https://www.python.org/static/community_logos/python-logo-master-v3-TM.png


The image will be saved in the Fetched_Images folder.
