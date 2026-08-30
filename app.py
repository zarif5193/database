```python
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


# =========================
# HOME / LOGIN PAGE
# =========================

@app.route("/")
def home():
    return render_template("index.html")


# =========================
# LOGIN
# =========================

@app.route("/login", methods=["POST"])
def login():

    email = request.form.get("email")
    password = request.form.get("password")

    print("Login Email:", email)
    print("Login Password:", password)

    return f"""
    <h2>Login Request Received</h2>
    <p>Email: {email}</p>
    <p>Password received successfully.</p>
    <br>
    <a href="/">Back to Login</a>
    """


# =========================
# REGISTER PAGE
# =========================

@app.route("/register")
def register():
    return render_template("register.html")


# =========================
# REGISTER FORM
# =========================

@app.route("/register", methods=["POST"])
def register_user():

    name = request.form.get("name")
    email = request.form.get("email")
    password = request.form.get("password")
    confirm_password = request.form.get("confirmPassword")

    if password != confirm_password:

        return """
        <h2>Passwords do not match!</h2>
        <a href="/register">Go Back</a>
        """

    print("New User")
    print("Name:", name)
    print("Email:", email)
    print("Password:", password)

    return f"""
    <h2>Registration Successful!</h2>

    <p>Welcome, {name}!</p>

    <p>Your account has been received.</p>

    <br>

    <a href="/">Go to Login</a>
    """


# =========================
# FORGOT PASSWORD PAGE
# =========================

@app.route("/forgot-password")
def forgot_password():
    return render_template("forgot-password.html")


# =========================
# PASSWORD RESET REQUEST
# =========================

@app.route("/forgot-password", methods=["POST"])
def reset_password():

    email = request.form.get("email")

    print("Password reset requested for:", email)

    return f"""
    <h2>Password Reset Request</h2>

    <p>If an account exists with:</p>

    <strong>{email}</strong>

    <p>a password reset link will be sent.</p>

    <br>

    <a href="/">Back to Login</a>
    """


# =========================
# RUN SERVER
# =========================

if __name__ == "__main__":
    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
```
