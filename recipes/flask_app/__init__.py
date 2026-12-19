from flask import Flask

app = Flask(__name__)
app.secret_key = 'password'
#password is for demo and to be set in activated verson

# DataBase name 
DB = 'recipes'

print('Flask app spinned up successefully!')
