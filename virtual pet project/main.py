# main.py

from pet_classes import Dog, Cat, Bird

# Create pets
my_dog = Dog("Buddy")
my_cat = Cat("Whiskers")
my_bird = Bird("Tweety")

def show_status(pet):
    print(f"\nStatus of {pet.name}: Health={pet.health}, Hunger={pet.hunger}, Energy={pet.energy}\n")

while True:
    print("\nChoose a pet:")
    print("1. Dog")
    print("2. Cat")
    print("3. Bird")
    print("4. Exit")
    choice = input("Enter choice: ")

    if choice == "4":
        print("Exiting... Bye!")
        break

    pet = None
    if choice == "1":
        pet = my_dog
    elif choice == "2":
        pet = my_cat
    elif choice == "3":
        pet = my_bird
    else:
        print("Invalid choice!")
        continue

    print("\nActions:")
    print("1. Feed")
    print("2. Play")
    print("3. Sleep")
    if isinstance(pet, Dog):
        print("4. Bark")
    elif isinstance(pet, Cat):
        print("4. Meow")
    elif isinstance(pet, Bird):
        print("4. Fly")

    action = input("Enter action: ")

    if action == "1":
        pet.feed()
    elif action == "2":
        pet.play()
    elif action == "3":
        pet.sleep()
    elif action == "4":
        if isinstance(pet, Dog):
            pet.bark()
        elif isinstance(pet, Cat):
            pet.meow()
        elif isinstance(pet, Bird):
            pet.fly()
    else:
        print("Invalid action!")

    show_status(pet)
