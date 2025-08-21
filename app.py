from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'any-random-string'

products = [
    {'id': 1, 'name': 'Wireless Mouse', 'price': 15.99},
    {'id': 2, 'name': 'Keyboard', 'price': 25.5},
    {'id': 3, 'name': 'Monitor', 'price': 199.99},
    {'id': 4, 'name': 'USB-C Charger', 'price': 12.49}
]

@app.route('/')
def index():
    if 'cart' not in session:
        session['cart'] = []
    return render_template('index.html', products=products, cart=session['cart'])

@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    product = next((item for item in products if item['id'] == product_id), None)
    if product:
        session['cart'].append(product)
        session.modified = True
    return redirect(url_for('index'))

@app.route('/remove_from_cart/<int:index>')
def remove_from_cart(index):
    session['cart'].pop(index)
    session.modified = True
    return redirect(url_for('index'))

@app.route('/checkout')
def checkout():
    session.pop('cart', None)
    return "<h1>Thank you for shopping! (This is a simulation)</h1><a href='/'>Back to Home</a>"

if __name__ == '__main__':
    app.run(debug=True)
