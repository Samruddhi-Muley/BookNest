# BookNest — Book Recommender System
BookNest is a web-based application that helps users discover new books, manage personal bookshelves, and receive personalized recommendations. Built with Flask, it features user authentication, favorites management, book similarity recommendations, and a modern Bootstrap UI.

# Features
1. User Registration & Login: Secure signup/login, password hashing.
2. Book Recommendation: Enter a book title to get similar book suggestions.
3. Bookshelf (Favorites): Save favorite books to your own personal shelf, view and manage them.
4. Top Books & Popular Picks: Explore trending titles.
5. Contact Page: Submit feedback or questions.
6. Responsive Design: Looks great on desktop and mobile.

# Tech Stack
1. Backend: Python, Flask, Flask-SQLAlchemy, SQLite
2. Frontend: HTML, CSS, Bootstrap 5, Jinja2
3. Recommendation Model: Scikit-learn, NumPy, Pandas
4. Persistence: CSV files for raw data, Pickle files for model artifacts

# Getting Started

**Prerequisites**

Python 3.8+

pip

**Setup Instructions**

**1. Clone the Repo**

git clone https://github.com/Samruddhi-Muley/BookNest.git

cd BookNest

**2. Create a Virtual Environment**

python -m venv venv

source venv/bin/activate  # On Linux/Mac

venv\Scripts\activate     # On Windows

**3. Install Dependencies**

pip install -r requirements.txt

**4. Run the App Locally**

flask run

The app will be available at http://127.0.0.1:5000.

**Usage**

Register or log in to access personalized features.

Use the "Recommend" page to get book suggestions.

Save favorite books to your bookshelf.

Manage your bookshelf from the "Bookshelf" page.

Use the "Contact" page for questions or feedback.

# Deployment

This project is ready for cloud deployment (e.g., Render, Heroku).

Ensure you have a valid requirements.txt and (for Render) a Procfile with web: gunicorn app:app.

Large files (like .pkl models or CSVs) may require Git LFS or hosting off-repo.

See your host’s documentation for environment variable setup and secret management.

# File Structure

├── app.py                 # Main Flask app

├── requirements.txt       # Python dependencies

├── Books.csv, Ratings.csv, Users.csv   # Data files

├── *.pkl                  # Serialized model objects

├── /templates/            # HTML templates

├── /instance/             # SQLite DB

├── /static/               # Static files (if present)

├── README.md              # Project documentation

# Notes

Book images should be linked via HTTPS for secure deployment.

For large files, see "Deployment" above.

See .gitignore for recommended folder/file exclusions.
