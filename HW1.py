from pymongo import MongoClient
from pymongo.errors import PyMongoError
from constants import MONGODB_URI


client = MongoClient(MONGODB_URI)
db = client["cats_database"]
collection = db["cats_collection"]




def create_cat(name: str, age: int, features: list):
    """Create new cat"""
    try:
        doc = {
            "name": name,
            "age": age,
            "features": features
        }
        result = collection.insert_one(doc)
        print(f"Кота додано. ID = {result.inserted_id}")
    except PyMongoError as e:
        print("Error:", e)




def read_all():
    """Print all cats"""
    try:
        cats = list(collection.find())
        if not cats:
            print("Колекція порожня.")
        else:
            for cat in cats:
                print(cat)
    except PyMongoError as e:
        print("Error:", e)


def read_by_name(name: str):
    """Found cat by name"""
    try:
        cat = collection.find_one({"name": name})
        if cat:
            print(cat)
        else:
            print("Кота з таким ім'ям не знайдено.")
    except PyMongoError as e:
        print("Error:", e)




def update_age(name: str, new_age: int):
    """Update age by name"""
    try:
        result = collection.update_one(
            {"name": name},
            {"$set": {"age": new_age}}
        )
        if result.matched_count:
            print("Вік оновлено.")
        else:
            print("Кота не знайдено.")
    except PyMongoError as e:
        print("Error:", e)


def add_feature(name: str, feature: str):
    """add features to cat"""
    try:
        result = collection.update_one(
            {"name": name},
            {"$push": {"features": feature}}
        )
        if result.matched_count:
            print("Характеристику додано.")
        else:
            print("Кота не знайдено.")
    except PyMongoError as e:
        print("Error:", e)




def delete_by_name(name: str):
    """Delete cat by name"""
    try:
        result = collection.delete_one({"name": name})
        if result.deleted_count:
            print("Кота видалено.")
        else:
            print("Кота з таким ім'ям немає.")
    except PyMongoError as e:
        print("Error:", e)


def delete_all():
    """Delete all"""
    try:
        count = collection.delete_many({}).deleted_count
        print(f"Видалено {count} документів.")
    except PyMongoError as e:
        print("Error:", e)




if __name__ == "__main__":

    create_cat("barsik", 3, ["ходить в капці", "дає себе гладити", "рудий"])
    create_cat("murzik", 5, ["сірий", "любить рибу"])


    print("\nВсі коти:")
    read_all()

    print("\nПошук за ім'ям:")
    read_by_name("barsik")


    print("\nОновлення віку:")
    update_age("barsik", 4)

    print("\nДодавання характеристики:")
    add_feature("barsik", "любить спати")


    print("\nВидалення кота:")
    delete_by_name("murzik")

    print("\nВидалення всіх документів:")
    delete_all()
