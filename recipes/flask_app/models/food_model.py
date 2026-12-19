from flask_app import app, DB
from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash, session, url_for, request, redirect
import re
from flask_bcrypt import Bcrypt
from flask_app.models import user_model
bcrypt = Bcrypt(app)

EMAIL_REGEX = re.compile('^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA]+$')


    #CREATE Food
class Food:
        
        def __init__(self, data):
            self.id = data["id"]
            self.user_id = data["user_id"]
            self.name = data["name"]
            self.description = data['description']
            self.option = data['option']
            self.instructions = data["instructions"]            
            self.created_at = data["created_at"]
            self.updated_at = data["updated_at"]
            self.host = None
    



    #---@@@ CREATE food MODELS @@@---#
    #---@@@ CREATE food MODELS @@@---#
        @classmethod
        def create_food(cls, data):
            if not cls.validate_food_data(data):
                return False

            query = '''
                INSERT INTO food (name, description, instructions, user_id)
                VALUES (%(name)s, %(description)s, %(instructions)s, %(user_id)s);
                '''

            return connectToMySQL(DB).query_db(query, data)



    #---@@@ READ food MODELS @@@---#
        @classmethod
        def get_all_food_W_hosts(cls):
            query = '''
                SELECT * 
                FROM food 
                LEFT JOIN user ON user.id = food.user_id; 
                '''
            results = connectToMySQL(DB).query_db(query)
            foodss = []
            if not results:
                return foodss
            for result in results:
                this_food = cls(result)
                this_food.host = user_model.User.instantiate_user(result)
                foodss.append(this_food)
            return foodss



        @classmethod
        def get_food_for_user(cls, data):
            query = '''
                SELECT * 
                FROM food 
                JOIN user ON user.id = food.user_id
                WHERE user.id = %(id)s;
                '''
            results = connectToMySQL(DB).query_db(query, data)
            foodss = []
            for result in results:
                this_food = cls(result)
                this_food.host = user_model.User.instantiate_user(result)
                foodss.append(this_food)
            return foodss




    #---@@@ READ ONE SINGLE food MODELS @@@---#
        @classmethod
        def read_one_food(cls, data):
            print(data)
            query = '''
                SELECT * FROM food JOIN user ON user.id = food.user_id WHERE food.id = %(id)s;
                '''
            results = connectToMySQL(DB).query_db(query, data)
            result = results[0]
            food = cls(result)
            food.host = user_model.User.instantiate_user(result)
            return food if result else None
            # return cls(result[0]) if result else None






    #---@@@ FETCH food AND CHECK FOR UNIQUENESS MODELS@@@---#
        @classmethod
        def is_name_unique(cls, name):
            query = '''
                SELECT * 
                FROM food
                WHERE name = %(name)s
                '''
            result = connectToMySQL(DB).query_db(query, {'name': name})
            return not result  # If the result is empty, the name is unique






    #---@@@ UPDATE food MODELS @@@---#
        @classmethod
        def update_food(cls, data):
            if not cls.validate_food_data(data):
                return False
            
            query = '''
                UPDATE food SET name = %(name)s, description = %(description)s, instructions = %(instructions)s                      
                WHERE id = %(id)s;
                '''
            connectToMySQL(DB).query_db(query, data)    
            
            flash('Food updated successfully', 'success')
            return redirect('/users/home')





    #---@@@ DELETE food MODELS @@@---#
        @classmethod
        def delete_food(cls, data):
            query = '''
                        DELETE FROM food 
                        WHERE id = %(id)s
                    '''
            results = connectToMySQL(DB).query_db(query, data)

            if results == None:
                return 'Successfully Deleted'
            else:
                return 'Failed to Delete'




    #---@@@ VALIDATION USER @@@---#
    #---@@@ VALIDATION USER @@@---#
        @classmethod
        def validate_food_data(cls, data):
            is_valid = True
            if len(data['name']) < 2:
                flash('name must be 2 or more characters')
                is_valid = False

            if len(data['description']) < 5:
                flash('Description must be 5 or more characters')
                is_valid = False

            if len(data['instructions']) < 10:
                flash('instructions must be atleast 10 character')
                is_valid = False


                
            # date_regex = re.compile(r'^\d{4}-\d{2}-\d{2}$')
            # if not date_regex.match(data['release_date']):
            #     flash('Invalid date format, please use YYYY-MM-DD.')
            #     is_valid = False

            

            

            return is_valid



        
