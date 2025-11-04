# app.py
from flask import Flask, render_template, request
from pet_classes import Dog, Cat, Bird

app = Flask(__name__)

# Create pets
pets = {
    "dog": Dog("Buddy"),
    "cat": Cat("Whiskers"),
    "bird": Bird("Tweety")
}

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""
    if request.method == "POST":
        pet_name = request.form["pet"]
        action = request.form["action"]
        pet = pets.get(pet_name)
        if action == "feed":
            pet.feed()
            message = f"{pet.name} has been fed!"
        elif action == "play":
            pet.play()
            message = f"{pet.name} played!"
        elif action == "sleep":
            pet.sleep()
            message = f"{pet.name} slept!"
        elif action == "special":
            if pet_name == "dog":
                pet.bark()
            elif pet_name == "cat":
                pet.meow()
            elif pet_name == "bird":
                pet.fly()
            message = f"{pet.name} performed its special action!"

    return render_template("index.html", pets=pets, message=message)

if __name__ == "__main__":
    app.run(debug=True)
