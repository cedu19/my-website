import psycopg2

conn = psycopg2.connect(host='localhost',port=5432,user='postgres',password='4522',dbname='my_duka')

#perform db operations
cur = conn.cursor()

def get_products():
    cur.execute("select * from products")
    products=cur.fetchall()
    return products



def insert_products(product_value):
    cur.execute("insert into products(name,buying_price,selling_price)values(%s,%s,%s)",product_value)
    conn.commit()
    

product1=('juice',60,90)
product2=('apple',100,150)
insert_products(product1)
insert_products(product2)

products=get_products()
# print(products)  

def get_stock():
    cur.execute("select * from stock")
    stock = cur.fetchall()
    return stock

def insert_stock(stock_value):
    cur.execute("insert into stock(pid,stock_quantity)values(%s,%s)",stock_value)
    conn.commit

# stock1=(90)
# insert_stock(stock1)
# stock = get_stock()


def get_sales():
    cur.execute("select * from sales")
    sales = cur.fetchall()
    return sales

def insert_sales(sales_values):
    cur.execute("insert into sales(pid,quantity)values(%s,%s)",sales_values)
    conn.commit()
    

sale1=(1,50)
sale2=(2,40)
insert_sales(sale1)
insert_sales(sale2)

sales=get_sales()
# print(sales)


def sales_per_day():
    cur.execute(""" 
select date(sales.created_at) as date, sum(products.selling_price * sales.quantity) as total_sales from sales join
products on sales.pid=products.id group by date
""")
    sales_day=cur.fetchall()
    return sales_day

x=sales_per_day()
# print(x)

def profit_per_product():
    cur.execute("""
select products.name as p_name, sum((products.selling_price - products.buying_price)* sales.quantity) as profit from sales
join products on sales.pid=products.id group by p_name

""")
    profit_product=cur.fetchall()
    return profit_product

def sales_per_product():
    cur.execute("""
select products.name as p_name , sum(products.selling_price * sales.quantity) as total_sales from products join sales on sales.pid=products.id group by p_name;
""")
    sales_product = cur.fetchall()
    return sales_product

def profit_per_day():
    cur.execute("""
select date(sales.created_at) as date, sum(selling_price - buying_price) as profit_per_day from sales join
products on sales.pid=products.id group by date
""")

    profit_day = cur.fetchall()
    return profit_day

# y=profit_per_day()
# print(y)

# y=profit_per_product()
# print(y)


def check_available_stock(pid):
    cur.execute("select sum(stock_quantity) from stock where pid = %s", (pid,))
    total_stock = cur.fetchone()[0] or 0

    cur.execute("select sum(quantity) from sales where pid = %s", (pid,))
    total_sold = cur.fetchone()[0] or 0

    return total_stock - total_sold

def insert_user(user_details):
    cur.execute("insert into users(full_name,email,phone_number,password) values (%s,%s,%s,%s)",user_details)
    conn.commit()

def check_user_exist(email):
    cur.execute("select * from users where email = %s", (email,))
    user = cur.fetchone()
    return user



# student=Student
#         name, age
#         artist, swimmer, dance

# phone=Phone
#       samsung, yom, d.o.purchase
#       taking photos and videos, gaming, calling

# dog=Dog
#     name, breed, age
#     barking, biting thief, swim


      








