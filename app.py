from flask import Flask, render_template, request, redirect, url_for
from models import db, Category, Product

from flask_migrate import Migrate


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventory.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

migrate = Migrate(app, db)

with app.app_context():
    db.create_all()

@app.route('/categories')
def list_categories():
    categories = Category.query.all()
    return render_template('categories.html', categories=categories)

@app.route('/categories/add', methods=['GET', 'POST'])
def add_category():
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        category = Category(name=name, description=description)
        db.session.add(category)
        db.session.commit()
        return redirect('/categories')
    return render_template('add_category.html')

@app.route('/products')
def list_products():
    products = Product.query.all()
    return render_template('products.html', products=products)

@app.route('/products/add', methods=['GET', 'POST'])
def add_product():
    categories = Category.query.all()
    if request.method == 'POST':
        name = request.form['name']
        price = float(request.form['price'])
        stock = int(request.form['stock'])
        category_id = int(request.form['category_id'])
        product = Product(name=name, price=price, stock=stock, category_id=category_id)
        db.session.add(product)
        db.session.commit()
        return redirect('/products')
    return render_template('add_product.html', categories=categories)

if __name__ == '__main__':
    app.run(debug=True) 