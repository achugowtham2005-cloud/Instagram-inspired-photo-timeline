# Smart Photo Timeline

An Instagram-inspired smart photo timeline application built with FastAPI, MySQL, SQLAlchemy, and Jinja2.

## Problem

Finding older photos in large photo collections can be difficult because users have to scroll through a large number of photos.

## Solution

Smart Photo Timeline provides a simple timeline-based search that allows users to quickly find older photos using the year and month.

## Features

- User registration and login
- Session-based authentication
- Instagram-inspired UI
- Profile picture upload
- Change and delete profile picture
- Photo upload
- Search photos by year and month
- MySQL database integration
- Logout functionality
- Responsive photo grid

## Technologies Used

- Python
- FastAPI
- MySQL
- SQLAlchemy
- Jinja2
- HTML
- CSS
- JavaScript
- Uvicorn

## Project Structure

```text
Photo Timeline/
│
├── main.py
├── models.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── static/
│   ├── style.css
│   ├── auth.css
│   └── script.js
│
└── templates/
    ├── index.html
    ├── login.html
    └── register.html