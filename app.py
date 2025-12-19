from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone, date


app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Author(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(50), nullable = False, unique=True)
    bio = db.Column(db.String, nullable = True)
    birth_year = db.Column(db.Integer, nullable = True)
    created_at = db.Column(db.DateTime, nullable = False, default= lambda: datetime.now(timezone.utc))
    books = db.relationship('Book', backref='author', lazy=True, cascade='all, delete-orphan')

    def to_dict(self):
        return {
            'id' : self.id,
            'name' : self.name,
            'bio' : self.bio,
            'birth_year' : self.birth_year,
            'created_at' : self.created_at.isoformat() if self.created_at else None,
            'books' : [book.to_dict() for book in self.books]

        }

class Book(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    title = db.Column(db.String(100), nullable = False)
    isbn = db.Column(db.String(13), nullable = True, unique = True)
    pages = db.Column(db.Integer, nullable = True)
    status = db.Column(db.String, default='wishlist', nullable=True)
    author_id = db.Column(db.Integer, db.ForeignKey('author.id'))
    created_at = db.Column(db.DateTime, nullable = False, default= lambda: datetime.now(timezone.utc))
    reading_sessions = db.relationship('ReadingSession', backref='book', lazy=True, cascade='all, delete-orphan')

    def to_dict(self):
         return {
             'id' : self.id,
             'title' : self.title,
             'isbn' : self.isbn,
             'pages' : self.pages,
             'status' : self.status,
             'author_id' : self.author_id,
             'created_at' : self.created_at.isoformat() if self.created_at else None,
             'reading_sessions' : [reading_sessions.to_dict() for reading_sessions in self.reading_sessions]
         }

class ReadingSession(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'))
    date = db.Column(db.Date, nullable=False, default=date.today)
    pages_read = db.Column(db.Integer, nullable = False)
    notes = db.Column(db.String(200), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            'id' : self.id,
            'book_id' : self.book_id,
            'date' : self.date.isoformat(),
            'pages_read' : self.pages_read,
            'notes' : self.notes,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

@app.route('/', methods=['GET'])
def welcome():
    return "Welcome to your library application"

@app.route('/authors', methods=['GET'])
def get_all_authors():
    authors = Author.query.all()
    return jsonify([author.to_dict() for author in authors])

@app.route('/authors/<int:author_id>', methods=['GET'])
def get_specific_author(author_id):
    author = Author.query.get(author_id)
    if not author:
        return jsonify({"Error" : "Author not found."}), 404

    return jsonify(author.to_dict()), 200

@app.route('/authors/<int:author_id>', methods=['PUT'])
def update_author_information(author_id):
    author = Author.query.get(author_id)
    if not author:
        return jsonify({"Error" : "No author found"}), 404
    data = request.get_json()
    if 'name' in data:
        author.name = data['name']
    if 'bio' in data:
        author.bio = data['bio']
    if 'birth_year' in data:
        author.birth_year = data['birth_year']

    db.session.commit()
    return jsonify(author.to_dict()), 200

@app.route('/authors', methods=['POST'])
def add_new_author():
    data = request.get_json()
    new_author = Author(
        name=data['name'],
        bio=data['bio'],
        birth_year=data['birth_year']
    )
    db.session.add(new_author)
    db.session.commit()
    return jsonify(new_author.to_dict()), 201

@app.route('/books', methods=['GET'])
def get_books():
    books = Book.query.all()
    return jsonify([book.to_dict() for book in books]), 200

@app.route('/books/<int:book_id>', methods=['GET'])
def get_specific_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({"Error" : "No book found."}), 404

    return jsonify(book.to_dict()), 200

@app.route('/books/<int:author_id>', methods=['POST'])
def add_book(author_id):
    author = Author.query.get(author_id)
    if not author:
        return jsonify({"Error" : "No author found."}), 404
    data = request.get_json()
    new_book = Book(
        title=data['title'],
        isbn=data['isbn'],
        pages=data['pages'],
        status=data['status'],
        author_id=author.id,
    )
    db.session.add(new_book)
    db.session.commit()
    return jsonify(new_book.to_dict()), 201

@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    data = request.get_json()
    book = Book.query.get(book_id)
    if not book:
        return jsonify({"Error" : "No book found."}), 404
    if 'title' in data:
        book.title = data['title']
    if 'isbn' in data:
        book.isbn = data['isbn']
    if 'pages' in data:
        book.pages = data['pages']
    if 'status' in data:
        book.status = data['status']

    db.session.commit()
    return jsonify(book.to_dict()), 200

@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({"Error" : "No book found."}), 404

    db.session.delete(book)
    db.session.commit()
    return '', 204

@app.route('/authors/<int:author_id>/books', methods=['GET'])
def get_authors_books(author_id):
    author = Author.query.get(author_id)
    if not author:
        return jsonify({"Error": "No author found."}), 404

    return jsonify([book.to_dict() for book in author.books]), 200

@app.route('/books/<int:book_id>/sessions', methods=['GET'])
def get_books_readingsessions(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({"Error": "No book found."}), 404

    return jsonify([session.to_dict() for session in book.reading_sessions]), 200

@app.route('/books/<int:book_id>/sessions', methods=['POST'])
def create_session_for_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        jsonify({"Error": "No book found."}), 404
    data = request.get_json()
    new_reading_session = ReadingSession(
        book_id=book.id,
        date=data['date'],
        pages_read=data['pages_read'],
        notes=data['notes']
    )
    db.session.add(new_reading_session)
    db.session.commit()
    return jsonify(new_reading_session.to_dict()), 201

@app.route('/books/status/<status>', methods=['GET'])
def get_books_by_status(status):
    valid_statuses = ['read', 'reading', 'wishlist']
    if status not in valid_statuses:
        jsonify({"Error": "Invalid status."}), 400
    books = Book.query.filter(Book.status == status).all()
    return jsonify([book.to_dict() for book in books]), 200

@app.route('/books/<int:book_id>/total-pages', methods=['GET'])
def total_pages_read_for_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({"Error" : "No book found."}), 404
    total_pages = sum(session.pages_read for session in book.reading_sessions)
    return jsonify({"Total Pages: ": total_pages}), 200

@app.route('/stats/total-pages', methods=['GET'])
def total_pages_read():
    reading_sessions = ReadingSession.query.all()
    total_pages = sum(session.pages_read for session in reading_sessions)

    return jsonify({"Total pages read": total_pages, "total_sessions": len(reading_sessions)}), 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        app.run(debug=True)

