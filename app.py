from flask import Flask, request, session, redirect

app = Flask(__name__)
app.secret_key = "libas_premium_secret"

users = {}

products = [
    {"id": 1, "name": "Red Kurti", "price": 200},
    {"id": 2, "name": "Blue Gown", "price": 550},
    {"id": 3, "name": "Green Kurti", "price": 300},
    {"id": 4, "name": "Black Gown", "price": 600},
    {"id": 5, "name": "Pink Kurti", "price": 250},
]

# ---------------- SIGNUP ----------------
@app.route('/signup', methods=['GET','POST'])
def signup():
    if request.method == 'POST':
        users[request.form['user']] = request.form['pass']
        return redirect('/login')

    return """
<!DOCTYPE html>
<html>
<head>
<title>Signup</title>
<style>
body{
margin:0;
height:100vh;
display:flex;
justify-content:center;
align-items:center;
font-family:Arial;
background:linear-gradient(135deg,#ff9a9e,#fad0c4);
}

.box{
background:rgba(255,255,255,0.9);
backdrop-filter:blur(10px);
padding:30px;
border-radius:20px;
width:300px;
text-align:center;
box-shadow:0 10px 30px rgba(0,0,0,0.2);
}

input{
width:90%;
padding:10px;
margin:8px;
border:none;
border-radius:10px;
background:#f1f1f1;
}

button{
width:100%;
padding:10px;
background:black;
color:white;
border:none;
border-radius:10px;
cursor:pointer;
}

a{display:block;margin-top:10px;color:black;}
</style>
</head>
<body>

<div class="box">
<h2>🛍 Create Account</h2>
<form method="POST">
<input name="user" placeholder="Username" required>
<input name="pass" type="password" placeholder="Password" required>
<button>Signup</button>
</form>
<a href="/login">Already have account? Login</a>
</div>

</body>
</html>
"""

# ---------------- LOGIN ----------------
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        u = request.form['user']
        p = request.form['pass']

        if u in users and users[u] == p:
            session['user'] = u
            session['cart'] = []
            return redirect('/')
        return "<h3 style='text-align:center'>Invalid Login</h3>"

    return """
<!DOCTYPE html>
<html>
<head>
<title>Login</title>
<style>
body{
margin:0;
height:100vh;
display:flex;
justify-content:center;
align-items:center;
font-family:Arial;
background:linear-gradient(135deg,#a18cd1,#fbc2eb);
}

.box{
background:rgba(255,255,255,0.9);
backdrop-filter:blur(10px);
padding:30px;
border-radius:20px;
width:300px;
text-align:center;
box-shadow:0 10px 30px rgba(0,0,0,0.2);
}

input{
width:90%;
padding:10px;
margin:8px;
border:none;
border-radius:10px;
background:#f1f1f1;
}

button{
width:100%;
padding:10px;
background:black;
color:white;
border:none;
border-radius:10px;
cursor:pointer;
}

a{display:block;margin-top:10px;color:black;}
</style>
</head>
<body>

<div class="box">
<h2>💬 Welcome Back</h2>
<form method="POST">
<input name="user" placeholder="Username">
<input name="pass" type="password" placeholder="Password">
<button>Login</button>
</form>
<a href="/signup">Create Account</a>
</div>

</body>
</html>
"""

# ---------------- HOME ----------------
@app.route('/')
def home():
    if "user" not in session:
        return redirect('/login')

    cart = session.get("cart", [])
    total = sum(i["price"] for i in cart)

    html = f"""
<!DOCTYPE html>
<html>
<head>
<title>Libas Collection</title>

<style>
body{{
margin:0;
font-family:Arial;
background:linear-gradient(135deg,#fdfbfb,#ebedee);
}}

.header{{
background:linear-gradient(90deg,#000,#333);
color:white;
padding:15px;
text-align:center;
font-size:22px;
letter-spacing:1px;
}}

.container{{
display:flex;
flex-wrap:wrap;
justify-content:center;
padding:20px;
}}

.card{{
background:white;
width:200px;
margin:15px;
padding:15px;
border-radius:15px;
text-align:center;
box-shadow:0 10px 25px rgba(0,0,0,0.1);
transition:0.3s;
}}

.card:hover{{
transform:translateY(-8px);
}}

.price{{
color:green;
font-weight:bold;
}}

button{{
width:100%;
padding:8px;
margin-top:5px;
border:none;
border-radius:10px;
cursor:pointer;
transition:0.3s;
}}

.add{{background:#000;color:white;}}
.pay{{background:green;color:white;}}

.cart{{
position:fixed;
right:20px;
top:90px;
background:rgba(255,255,255,0.9);
backdrop-filter:blur(10px);
padding:15px;
width:230px;
border-radius:15px;
box-shadow:0 10px 20px rgba(0,0,0,0.2);
}}

.logout{{
position:fixed;
top:15px;
right:20px;
background:red;
color:white;
padding:8px 12px;
border-radius:8px;
text-decoration:none;
}}
</style>

</head>
<body>

<div class="header">🛍 LIBAS COLLECTION PREMIUM STORE</div>
<a class="logout" href="/logout">Logout</a>

<div class="container">
"""

    for p in products:
        html += f"""
        <div class="card">
            <h4>{p['name']}</h4>
            <p class="price">₹{p['price']}</p>
            <a href="/add/{p['id']}"><button class="add">Add to Cart</button></a>
        </div>
        """

    html += f"""
</div>

<div class="cart">
<h3>🛒 Cart</h3>
<p>User: {session['user']}</p>
<p>Items: {len(cart)}</p>
<p><b>Total: ₹{total}</b></p>

<a href="/checkout"><button class="pay">Checkout</button></a>
<a href="/clear"><button style="margin-top:5px;background:black;color:white;">Clear</button></a>
</div>

</body>
</html>
"""
    return html

# ---------------- ADD ----------------
@app.route('/add/<int:pid>')
def add(pid):
    cart = session.get("cart", [])
    for p in products:
        if p["id"] == pid:
            cart.append(p)
    session["cart"] = cart
    return redirect("/")

# ---------------- CHECKOUT ----------------
@app.route('/checkout')
def checkout():
    cart = session.get("cart", [])
    total = sum(i["price"] for i in cart)

    return f"""
<h1 style='text-align:center;margin-top:100px;'>💳 Checkout</h1>
<h2 style='text-align:center'>Total: ₹{total}</h2>

<form action="/success" method="POST" style="text-align:center">
<button style="padding:10px 20px;background:green;color:white;border:none;border-radius:10px;">
Pay Now
</button>
</form>
"""

# ---------------- SUCCESS ----------------
@app.route('/success', methods=['POST'])
def success():
    session['cart'] = []
    return "<h1 style='text-align:center;margin-top:100px;'>🎉 Payment Successful!</h1><a href='/'>Go Back</a>"

# ---------------- CLEAR ----------------
@app.route('/clear')
def clear():
    session['cart'] = []
    return redirect("/")

# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)