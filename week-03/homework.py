def string_operations():
    sentence = "Python is an interesting programming language"

    print(len(sentence))
    print(sentence[:10])
    print(sentence[-10:])

    new_sentence = sentence.replace("interesting", "powerful")
    print(new_sentence)
    print(new_sentence.upper())
    print(new_sentence.lower())


def build_profile(name, surname, age, city, favorite_language, hobby):
    return f"""========== MY PROFILE ==========

Name: {name} {surname}
Age: {age}
City: {city}
Favorite programming language: {favorite_language}
Hobby: {hobby}

================================"""


def my_profile():
    name = input("Name: ")
    surname = input("Surname: ")
    age = input("Age: ")
    city = input("City: ")
    favorite_language = input("Favorite programming language: ")
    hobby = input("Hobby: ")

    print()
    print(build_profile(name, surname, age, city, favorite_language, hobby))


if __name__ == "__main__":
    string_operations()
    print()
    my_profile()
