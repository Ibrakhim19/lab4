from flask import Flask, jsonify, request, abort, make_response

app = Flask(__name__)

books = [
    {"id": 1, "title": "Абай жолы", "author": "М. Әуезов", "year": 1942},
    {"id": 2, "title": "Қарагөз", "author": "Ә. Қожа", "year": 2001}
]
next_id = 3

@app.errorhandler(404)
def not_found(error):
    return make_response(jsonify({'error': 'Resource not found'}), 404)

@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = next((b for b in books if b['id'] == book_id), None)
    if book is None:
        abort(404)
    return jsonify(book)

@app.route('/books', methods=['POST'])
def create_book():
    global next_id
    if not request.json:
        abort(400)
    data = request.json
    if 'title' not in data or 'author' not in data or 'year' not in data:
        abort(400)
    new_book = {
        'id': next_id,
        'title': data['title'],
        'author': data['author'],
        'year': data['year']
    }
    books.append(new_book)
    next_id += 1
    return jsonify(new_book), 201

@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    book = next((b for b in books if b['id'] == book_id), None)
    if book is None:
        abort(404)
    data = request.json
    if not data:
        abort(400)
    for key in ['title', 'author', 'year']:
        if key in data:
            book[key] = data[key]
    return jsonify(book)

@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    global books
    book = next((b for b in books if b['id'] == book_id), None)
    if book is None:
        abort(404)
    books = [b for b in books if b['id'] != book_id]
    return jsonify({'result': True})

if __name__ == '__main__':
    app.run(debug=True)
