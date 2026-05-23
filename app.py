from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "secret123"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == "student" and password == "123":
            session['user'] = username
            return redirect('/dashboard')
        else:
            return "Wrong username or password!<br><a href='/login'>Try Again</a>"
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/login')
    return """
        <h2>Welcome to Dashboard!</h2>
        <p><a href='/exam'>🚀 Start Exam</a></p>
        <p><a href='/logout'>Logout</a></p>
    """

@app.route('/exam')
def exam():
    if 'user' not in session:
        return redirect('/login')
    return render_template('exam.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')
@app.route('/result')
def result():
    if 'user' not in session:
        return redirect('/login')
    return """
        <h2>🎉 Exam Completed!</h2>
        <p>Thank you for submitting the exam.</p>
        <p><strong>Your Score: 8 / 10</strong></p>
        <br>
        <a href="/dashboard">← Back to Dashboard</a>
    """
if __name__ == '__main__':
    app.run(debug=True)