from flask_app import app
from flask_app.controllers import food_controller, user_controller

if __name__ == '__main__':
    app.run(debug=True, port ="port")
    #port is hidden for this public available version