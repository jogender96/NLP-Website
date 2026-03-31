from flask import Flask,render_template ,request,redirect,session
from db import Database
import api
app = Flask(__name__)
app.secret_key = "super_secret_key_123"

dbo = Database()
@app.route('/')
def index():
    return render_template('login.html')
    

@app.route('/register')
def register():
    return render_template('register.html')    

# html code -> flask (app.py) -> json file => this is my goal
# POST -> some privacy info send to the flask 
@app.route('/perform_register', methods=['POST'])
def perform_register():
    name = request.form.get('user_name')
    email = request.form.get('user_email')
    password = request.form.get('user_password')

    res = dbo.insert(name, email, password)

    if res:
        return render_template('login.html',message = 'Registration successfully kindly login please')
    else:
        return render_template('register.html',message="please enter right email")   
    
@app.route('/perform_login', methods=['POST'])
def perform_login():
    email = request.form.get('user_email')
    password = request.form.get('user_password')

    res = dbo.search(email, password)
    if res:
        session['logged_in'] = 1
        return redirect('/profile')
    else:
        return render_template('login.html',message='incorrect email/password')

@app.route('/profile')
def profile():
    if session:
        return render_template('profile.html')
    else:
        return redirect ('/')    

@app.route('/ner')
def ner():
    if session:
     return render_template('ner.html')
    else:
        return redirect('/') 

# Route: Perform NER analysis on user-submitted text
# Uses spaCy (in api.py) to find real entities like Person, Org, Location, Date etc.
@app.route('/perform_ner',methods=['post'])
def perform_ner():
    if session:
        text = request.form.get('ner_text')
        # Call spaCy NER function from api.py
        res = api.ner(text)
        # Pass the result dict to ner.html template for display
        return render_template('ner.html', res=res)
    else:
        return redirect('/')    

# ============ SENTIMENT ANALYSIS ============

# Route: Show the sentiment analysis page
@app.route('/sentiment')
def sentiment():
    if session:
        return render_template('sentiment.html')
    else:
        return redirect('/')

# Route: Perform sentiment analysis on user-submitted text
# Uses TextBlob (in api.py) to determine if text is Positive, Negative, or Neutral
@app.route('/perform_sentiment', methods=['post'])
def perform_sentiment():
    if session:
        text = request.form.get('sentiment_text')
        # Call sentiment analysis function from api.py
        res = api.sentiment_analysis(text)
        # Pass the result dict to sentiment.html template for display
        return render_template('sentiment.html', res=res)
    else:
        return redirect('/')

# ============ ABUSE DETECTION ============

# Route: Show the abuse detection page
@app.route('/abuse')
def abuse():
    if session:
        return render_template('abuse.html')
    else:
        return redirect('/')

# Route: Perform abuse detection on user-submitted text
# Uses keyword matching + TextBlob sentiment (in api.py) to flag abusive language
@app.route('/perform_abuse', methods=['post'])
def perform_abuse():
    if session:
        text = request.form.get('abuse_text')
        # Call abuse detection function from api.py
        res = api.abuse_detection(text)
        # Pass the result dict to abuse.html template for display
        return render_template('abuse.html', res=res)
    else:
        return redirect('/')

app.run(debug=True)
