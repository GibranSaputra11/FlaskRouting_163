from flask import Flask, redirect, url_for, request, render_template
app = Flask(__name__)

@app.route('/')
def index():
   return render_template('login.html')

@app.route('/hallo', methods=['POST'])
def hallo():
   username = request.form['username']
   password = request.form['password']
   return render_template('hallo.html', username=username, password=password)
   

if __name__ == '__main__':
   app.run(debug = True)