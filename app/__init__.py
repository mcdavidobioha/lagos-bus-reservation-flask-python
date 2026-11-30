from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
import logging
import os


def required_env(name):
    value = os.environ.get(name)
    if not value or not value.strip():
        raise RuntimeError(f'Set {name} before starting the app.')
    return value

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = required_env('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = True
app.config['SQLALCHEMY_ECHO'] = True
app.secret_key = required_env('FLASK_SECRET_KEY')

logging.basicConfig()
logger = logging.getLogger('sqlalchemy.engine')
logger.setLevel(logging.DEBUG)

db = SQLAlchemy(app)

from app.routes.user import users_route
from app.routes.location import locations_route
from app.routes.bus import bus_route
from app.routes.search import search_route
from app.routes.userapp import user_app_route
from app.routes.control import control_app_route
from app.routes.reservation import reserve_route
from app.routes.ticket import tickets_routes




app.register_blueprint(users_route)
app.register_blueprint(locations_route)
app.register_blueprint(bus_route)
app.register_blueprint(user_app_route)
app.register_blueprint(control_app_route)
app.register_blueprint(reserve_route)
app.register_blueprint(tickets_routes)




@app.route('/home')
@app.route('/')
def home():
    path = 'Home'
    return render_template('web/index.html', path=path)


@app.errorhandler(404)
def page_not_found(e):
    path = '404'
    return render_template('404.html', path=path)




app.add_url_rule("/", endpoint="index")

if __name__ == '__main__':
    app.run()
