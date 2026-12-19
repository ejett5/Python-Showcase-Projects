from flask_app import app
from flask import Flask, render_template, redirect, request, session, flash, url_for
# from flask_app.models import food_model, user_model
from flask_app.models.food_model import Food
from flask_app.models.user_model import User

# CREATE ADVENTURE CONTROLLER
@app.route('/food/create', methods=['GET'])
def create_page():
    user_id = session.get('user_id')  # Fetch user ID from session
    if user_id is None:
        flash('User not logged in')
        return redirect('/')
    return render_template('CreateFood.html')



@app.route('/food/create', methods=['POST'])
def create_food():
    data = {**request.form, 
            'user_id': session.get('user_id')
            }
    if Food.create_food(data):
        return redirect('/users/home')
    else:
        flash('Error creating recipe')
        return redirect('/food/create')



#------------------- SECTION CHANGE ---------------#


# READ Food CONTROLLER
@app.route('/food/view/<int:food_id>')
def view_food(food_id):
    if 'user_id' not in session:
        flash('Login to view this page')
        session.clear()
        return redirect('/')

    user_id = session['user_id']

    food = Food.read_one_food(
        {"id": food_id}
    )
    return render_template('ViewRecipe.html', food = food)



####  below is not needed as it was a fix to bug that was caused by a logic error in the model  
    # Use the Food class method to get all foods with hosts
    # foods = Food.get_all_food_W_hosts() 

    # # Find the selected food by matching the food_id
    # selected_food = next((food for food in foods if food.id == food_id), None)

    

    # if selected_food:
    #     return render_template('ViewRecipe.html', food= selected_food)  #not need lines 
    # else:
    #     flash('Food not found')
    #     return redirect('/')





#------------------- SECTION CHANGE ---------------#


# -@@@@@ UPDATE Food PAGE @@@@@@-
@app.route('/food/edit/<int:food_id>', methods=['GET'])
def show_edit_food(food_id):
    if 'user_id' not in session:
        flash('Login to view this page')
        session.clear()
        return redirect('/')

    data = {
        'id': food_id
    }



    food = Food.read_one_food(data)

    return render_template('edit_food.html', food=food)


#! Route to update a single food
@app.route('/food/edit/<int:food_id>', methods=['POST'])
def update_single_food(food_id):
    food_data = {
        'id': food_id,
        'user_id': session['user_id'],
        'name': request.form['name'],
        'option': request.form.getlist('option'),
        'description': request.form['description'],
        'instructions': request.form['instructions'],
                
    }
    

    Food.update_food(food_data)
    flash('Food updated successfully', 'success')
    return redirect('/users/home')





#------------------- SECTION CHANGE ---------------#





# DELETE ADVENTURE CONTROLLER
# DELETE ADVENTURE CONTROLLER
# DELETE ADVENTURE CONTROLLER
@app.route('/food/delete/<int:food_id>')
def delete_food(food_id):
    # Check if the user is logged in
    if 'user_id' not in session:
        flash('Login to view this page')
        session.clear()
        return redirect('/')

    this_food = {
        'id': food_id,
        'user_id': session['user_id']
    }

    Food.delete_food(this_food)

    return redirect('/users/home')


#------------------- SECTION CHANGE ---------------#



# Route to display food details and increase button
@app.route('/food/view/<int:food_id>', endpoint='view_single_food')
def view_food(food_id):
    if 'user_id' not in session:
        flash('Login to view this page')
        session.clear()
        return redirect('/')

    user_id = session['user_id']

    current_user = User.get_user_by_id(user_id)  # Assuming you have a method to get user by ID

    foods = Food.get_all_foods_W_hosts()
    selected_food = next((food for food in foods if food.id == food_id), None)

    if selected_food:
        return render_template('view_singular_food.html', food=selected_food, current_user=current_user)
    else:
        flash('Food not found')
        return redirect('/')