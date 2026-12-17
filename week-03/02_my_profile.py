def build_profile(name, surname, age, city, favorite_language, hobby):
    return f"""========== MY PROFILE ==========

Name: {name} {surname}
Age: {age}
City: {city}
Favorite programming language: {favorite_language}
Hobby: {hobby}

================================"""


def main():
    name = input("Name: ")
    surname = input("Surname: ")
    age = input("Age: ")
    city = input("City: ")
    favorite_language = input("Favorite programming language: ")
    hobby = input("Hobby: ")

    print()
    print(build_profile(name, surname, age, city, favorite_language, hobby))


if __name__ == "__main__":
    main()
