from app import app, db, Book, ReadingSession, Author
from datetime import date
with app.app_context():
    db.drop_all()
    db.create_all()

    cs_lewis = Author(name='C.S. Lewis', bio='British writer and theologian', birth_year=1898)
    mcmeekin = Author(name='Sean McMeekin', bio='American historian specializing in WWI and Russian history',
                      birth_year=1974)
    huntington = Author(name='Samuel Huntington', bio='American political scientist', birth_year=1927)

    db.session.add_all([cs_lewis, mcmeekin, huntington])
    db.session.commit()

    # Books
    books = [
        # C.S. Lewis books
        Book(title='Mere Christianity', isbn='9780060652920', pages=227, status='read', author_id=cs_lewis.id),
        Book(title='The Screwtape Letters', isbn='9780060652937', pages=209, status='read', author_id=cs_lewis.id),
        Book(title='The Great Divorce', isbn='9780060652951', pages=146, status='reading', author_id=cs_lewis.id),

        # Sean McMeekin books
        Book(title='The Russian Revolution', isbn='9780465039906', pages=324, status='read', author_id=mcmeekin.id),
        Book(title='The Ottoman Endgame', isbn='9781594204159', pages=564, status='wishlist', author_id=mcmeekin.id),

        # Samuel Huntington books
        Book(title='The Clash of Civilizations', isbn='9781451628975', pages=367, status='read', author_id=huntington.id),
        Book(title='Political Order in Changing Societies', isbn='9780300116205', pages=488, status='wishlist',
             author_id=huntington.id),
        Book(title='Who Are We?', isbn='9780684870540', pages=428, status='reading', author_id=huntington.id),
    ]

    db.session.add_all(books)
    db.session.commit()

    # Reading Sessions (for books marked as 'read' or 'reading')
    # Mere Christianity reading sessions
    sessions = [
        ReadingSession(book_id=books[0].id, date=date(2024, 11, 1), pages_read=45, notes='Introduction and Book I'),
        ReadingSession(book_id=books[0].id, date=date(2024, 11, 5), pages_read=52,
                       notes='Book II - excellent section on morality'),
        ReadingSession(book_id=books[0].id, date=date(2024, 11, 10), pages_read=60, notes='Book III - Christian behavior'),
        ReadingSession(book_id=books[0].id, date=date(2024, 11, 18), pages_read=70, notes='Finished! Powerful ending'),

        # Screwtape Letters reading sessions
        ReadingSession(book_id=books[1].id, date=date(2024, 10, 15), pages_read=50,
                       notes='First 10 letters - creative format'),
        ReadingSession(book_id=books[1].id, date=date(2024, 10, 20), pages_read=80, notes='Letters 11-20'),
        ReadingSession(book_id=books[1].id, date=date(2024, 10, 28), pages_read=79, notes='Completed - brilliant satire'),

        # The Great Divorce (currently reading)
        ReadingSession(book_id=books[2].id, date=date(2024, 12, 1), pages_read=40, notes='Started - interesting allegory'),
        ReadingSession(book_id=books[2].id, date=date(2024, 12, 8), pages_read=35, notes='Midway through'),

        # The Russian Revolution reading sessions
        ReadingSession(book_id=books[3].id, date=date(2024, 9, 5), pages_read=60, notes='Setting the stage - pre-1917'),
        ReadingSession(book_id=books[3].id, date=date(2024, 9, 12), pages_read=75, notes='February Revolution'),
        ReadingSession(book_id=books[3].id, date=date(2024, 9, 20), pages_read=90, notes='Rise of Bolsheviks'),
        ReadingSession(book_id=books[3].id, date=date(2024, 9, 28), pages_read=99,
                       notes='Finished - comprehensive account'),

        # Clash of Civilizations reading sessions
        ReadingSession(book_id=books[5].id, date=date(2024, 8, 1), pages_read=80, notes='Core thesis - fascinating'),
        ReadingSession(book_id=books[5].id, date=date(2024, 8, 10), pages_read=120,
                       notes='Analysis of different civilizations'),
        ReadingSession(book_id=books[5].id, date=date(2024, 8, 22), pages_read=167, notes='Completed - prescient work'),

        # Who Are We? (currently reading)
        ReadingSession(book_id=books[7].id, date=date(2024, 12, 10), pages_read=85, notes='American identity discussion'),
        ReadingSession(book_id=books[7].id, date=date(2024, 12, 15), pages_read=90, notes='Immigration chapters'),
    ]

print("Database seeded.")