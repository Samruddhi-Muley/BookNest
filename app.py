from flask import Flask,render_template,request, flash, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import pickle
import numpy as np

app = Flask(__name__)

app.secret_key = 'udnegts$$2fnudttxcdai&&##@wygaissy'

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'  # or your chosen DB
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

class Favorite(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    book_title = db.Column(db.String(250), nullable=False)
    book_author = db.Column(db.String(250), nullable=False)
    book_image = db.Column(db.String(500), nullable=True)


popular_df = pickle.load(open('popular.pkl','rb'))
pt = pickle.load(open('pt.pkl','rb'))
books = pickle.load(open('books.pkl','rb'))
similarity_scores = pickle.load(open('similarity_scores.pkl','rb'))

@app.route('/')
def index():
    return render_template('index.html',
                           book_name = list(popular_df['Book-Title'].values),
                           author=list(popular_df['Book-Author'].values),
                           image=list(popular_df['Image-URL-M'].values),
                           votes=list(popular_df['num_of_rating'].values),
                           rating=list(popular_df['avg_rating'].values)
                           )

@app.route('/recommend')
def recommend_ui():
    return render_template('recommend.html')

@app.route('/recommend_books',methods=['post'])
def recommend():
    user_input = request.form.get('user_input').strip()
    matches = np.where(pt.index.str.lower() == user_input.lower())[0]

    if matches.size == 0:
        flash("Sorry! This book is not in our system. Please try another title.")
        return render_template('recommend.html', data=[])

    index = matches[0]

    similar_items = sorted(list(enumerate(similarity_scores[index])), key=lambda x: x[1], reverse=True)[1:5]

    data = []
    for i in similar_items:
        item = []
        temp_df = books[books['Book-Title'] == pt.index[i[0]]]
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values))

        data.append(item)

    print(data)

    return render_template('recommend.html',data=data)

@app.route('/contact', methods=['GET', 'POST'])

def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        # Example action: just print to console for now
        print(f"Contact message from {name} ({email}): {message}")

        flash('Thank you for reaching out! We will respond soon.', 'success')
        return redirect(url_for('contact'))

    return render_template('contact.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        hashed_pw = generate_password_hash(password)

        # Check if user or email already exists
        if User.query.filter((User.username == username) | (User.email == email)).first():
            flash('Username or email already exists!', 'danger')
            return redirect(url_for('register'))

        new_user = User(username=username, email=email, password=hashed_pw)
        db.session.add(new_user)
        db.session.commit()
        flash('Account created successfully!', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['username'] = user.username
            flash('Logged in successfully!', 'success')
            return redirect(url_for('index'))
        flash('Invalid credentials. Please try again.', 'danger')
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))


from flask import abort

@app.route('/add_favorite', methods=['POST'])
def add_favorite():
    if 'user_id' not in session:
        flash('Please log in to save favorites.', 'warning')
        return redirect(url_for('login'))

    user_id = session['user_id']
    title = request.form.get('book_title')
    author = request.form.get('book_author')
    image = request.form.get('book_image')
    if not (title and author):
        abort(400)

    # Prevent duplicate favorites
    existing = Favorite.query.filter_by(user_id=user_id, book_title=title, book_author=author).first()
    if existing:
        flash('Book already in your bookshelf.', 'info')
        return redirect(request.referrer or url_for('index'))

    fav = Favorite(user_id=user_id, book_title=title, book_author=author, book_image=image)
    db.session.add(fav)
    db.session.commit()
    flash('Book added to your bookshelf!', 'success')
    return redirect(request.referrer or url_for('index'))

@app.route('/bookshelf')
def bookshelf():
    if 'user_id' not in session:
        flash('Please log in to view your bookshelf.', 'warning')
        return redirect(url_for('login'))
    user_id = session['user_id']
    favorites = Favorite.query.filter_by(user_id=user_id).all()
    return render_template('bookshelf.html', favorites=favorites)

@app.route('/remove_favorite/<int:favorite_id>', methods=['POST'])
def remove_favorite(favorite_id):
    if 'user_id' not in session:
        flash('Please log in.', 'warning')
        return redirect(url_for('login'))
    fav = Favorite.query.get_or_404(favorite_id)
    if fav.user_id != session['user_id']:
        abort(403)
    db.session.delete(fav)
    db.session.commit()
    flash('Book removed from your bookshelf.', 'info')
    return redirect(url_for('bookshelf'))


if __name__ == '__main__':
    app.run(debug=True)