from flask import Flask,render_template,request,redirect,url_for,flash,session
from database import get_products, sales_per_day, get_sales, insert_products,insert_stock, insert_sales ,get_stock , profit_per_product ,profit_per_product,sales_per_product,profit_per_day, check_available_stock , check_user_exist , insert_user
from flask_bcrypt import Bcrypt
from functools import wraps

#Flask instance
app = Flask(__name__)

#Bcrypt instance
bcrypt = Bcrypt(app)

app.secret_key = '4522'


@app.route('/')
def home():
    return render_template('index.html')

def login_required(f):
    @wraps(f)
    def protected(*args,**kwargs):
        if 'email' not in session:
            return redirect(url_for('login'))
        return f(*args,**kwargs)
    return protected


#/ - index route - default route or location a user lands in when they first open an application
#@app.route('/') - decorator function
#def home()  -view function -responsible for returning some data / some response when a user accesse a route
#app.run - starts a development server and runs our application
#N/B - every view function must have its own unique name

 
@app.route('/product')
@login_required
def product():
    products_data = get_products()
    sales_data = get_sales()
    return render_template('product.html', products_data = products_data, sales_data = sales_data)

@app.route('/add_product',methods=['GET','POST'])
def add_product():
    if request.method == 'POST':
        product_name = request.form['p_name']
        buying_price = request.form['b_price']
        selling_price = request.form['s_price']

        new_product = (product_name,buying_price,selling_price)
        insert_products(new_product)
        flash("Product added successfully",'success')
    return redirect(url_for('product'))


@app.route('/stock')
@login_required
def stock():
   products_data = get_products()
   stock_data = get_stock()
   return render_template('stock.html',products_data = products_data,stock_data = stock_data)

@app.route('/add_stock', methods = ['GET','POST'])
def add_stock():
     if request.method == 'POST':
        pid = request.form['p_id']
        stock_quantity = request.form['s_quantity']



        new_stock = (pid,stock_quantity)
        insert_stock(new_stock)
        flash("Stock successfully added",'success')
     return redirect(url_for('stock'))
   

@app.route('/dashboard')
@login_required
def dashboard():
    sales_product = sales_per_product()
    sales_day = sales_per_day()

    profit_product = profit_per_product()
    profit_day = profit_per_day()

    product_names = [i[0] for i in sales_product]
    s_product = [i[1] for i in sales_product]
    p_profit = [i[1] for i in profit_product]

    dates = [i[0] for i in sales_day]
    dates_sales = [i[1] for i in sales_day]
    dates_profit = [i[1] for i in profit_day]


    return render_template('dashboard.html',product_names = product_names, s_product = s_product, p_profit = p_profit, dates = dates, dates_sales = dates_sales, dates_profit = dates_profit )

@app.route('/register' , methods=['GET','POST'])
def register():
    if request.method == 'POST':
        full_name = request.form ['name']
        email = request.form ['mail']
        phone_number = request.form ['number']
        password = request.form ['pass']

        existing_user = check_user_exist(email)

        if not existing_user:
            hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
            new_user = (full_name,email,phone_number,hashed_password)
            insert_user(new_user)
            flash("User registered successfully",'success')
            return redirect(url_for('login'))
        else:
            flash("User with this email already exists",'danger')



    return render_template('register.html')

@app.route('/login', methods = ['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form ['mail']
        password = request.form ['pass']

        existing_user = check_user_exist(email)

        if existing_user:
            if bcrypt.check_password_hash(existing_user[-1],password):
                session['mail'] = email
                flash("Login successful",'success')
                return redirect(url_for('dashboard'))
            else:
                flash("Incorrect password",'danger')
        else:
            flash("User not registered",'danger')


    return render_template('login.html')

@app.route('/sales')
@login_required
def sales():
    sales_data = get_sales()
    products_data = get_products()
    sales_per_day_data = sales_per_day()
    return render_template('sales.html', sales_per_day_data = sales_per_day_data, products_data = products_data , sales_data = sales_data)

@app.route('/add_sales', methods = ['GET','POST'])
def add_sales():
    if request.method == 'POST':
        pid = request.form['p_id']
        quantity =request.form['s_quantity']

        available_stock = check_available_stock(pid)

        if float(quantity) > available_stock:
            flash('Insufficient stock','danger')
            return redirect(url_for('sales'))

        new_sale = (pid,quantity)
        insert_sales(new_sale)
        flash("Sale was made successful",'success')
    return redirect(url_for('sales'))


@app.route('/logout')
def logout():
    session.pop('email',None)
    flash("Logout successfully")
    return redirect(url_for('login'))




app.run(debug=True)


# form checklist to post data
# 1.action Attribute - specifies the route in which the form data is to be ubmitted
# 2.method attribute - this specifies what the server should do with the data 
        #a)get - used to get data from server side to client
        #b)post - used to get data from client to server e.g 
        #c)put - used to update data from client to server
        #d)delete - used to egt rid of data


# 3.name attribute - form data sent to the server is sent in form of key-value pairs
#                   -key is specified in the name attribute of an input
#                   -request object uses the key to access and extract form data
#  
# 4.input attribute 
# 5.button of type submit


#post sales and stock data - task