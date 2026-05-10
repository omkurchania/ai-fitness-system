from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():

    name = request.form['name']
    age = int(request.form['age'])
    gender = request.form['gender']
    height = float(request.form['height'])
    weight = float(request.form['weight'])
    goal = request.form['goal']

    # BMI Calculation
    height_m = height / 100
    bmi = round(weight / (height_m ** 2), 2)

    category = ""
    workout = ""
    diet = ""
    calories = ""

    # AI Recommendation Logic
    if bmi < 18.5:
        category = "Underweight"
        workout = "Strength training, squats, pushups, light cardio"
        diet = "Milk, banana, peanut butter, rice, eggs, dry fruits"
        calories = "2500 - 2800 kcal/day"

    elif bmi >= 18.5 and bmi < 25:
        category = "Normal Weight"
        workout = "Jogging, yoga, cardio, mixed exercises"
        diet = "Balanced diet with fruits, vegetables and proteins"
        calories = "2000 - 2300 kcal/day"

    else:
        category = "Overweight"
        workout = "Running, cycling, HIIT, cardio workouts"
        diet = "Oats, salad, grilled food, fruits, low sugar diet"
        calories = "1500 - 1800 kcal/day"

    water = round(weight * 0.033, 1)

    return render_template(
        'result.html',
        name=name,
        age=age,
        gender=gender,
        bmi=bmi,
        category=category,
        workout=workout,
        diet=diet,
        calories=calories,
        water=water,
        goal=goal
    )

if __name__ == '__main__':
    app.run(debug=True)