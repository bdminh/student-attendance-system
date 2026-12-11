from flask import Flask
from flask_cors import CORS
from flask_mail import Mail
import os

app = Flask(__name__)

# Check Configuration section for more details
SESSION_TYPE = 'filesystem'
app.secret_key = 'JeffersonHope'

app.config.from_object(__name__)

CORS(app, resources={r"/api/*": {"origins": "*"}})

app.config['DEBUG'] = False
app.config['TESTING'] = False
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USE_TSL'] = False
app.config['MAIL_USE_SSL'] = True
app.config['MAIL_USERNAME'] = "duyminh12300@gmail.com"
app.config['MAIL_PASSWORD'] = ""
app.config['MAIL_DEFAULT_SENDER'] = 'duyminh12300@gmail.com'
app.config['MAIL_MAX_EMAILS'] = None
app.config['MAIL_SUPPRESS_SEND'] = False
app.config['MAIL_ASCII_ATTACHMENT'] = False
mail = Mail(app)

#DB và các folder khác nằm trong myapp
path_root = os.path.dirname(os.path.abspath(__file__))

os.chdir(path_root)