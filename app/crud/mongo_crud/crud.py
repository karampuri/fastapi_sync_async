from ...database import get_mongo_db
from app.core.utility import generate_dummy_record
def insert_item(collection_name: str, item: dict):
    db = get_mongo_db()
    collection = db[collection_name]
    result = collection.insert_one(item)
    return str(result.inserted_id)

def get_items(collection_name: str, limit: int = 100):
    db = get_mongo_db()
    # print(f"inside get_items db: {db}")
    collection = db[collection_name]
    return list(collection.find().limit(limit))

def find_item(collection_name: str, id: int):
    db = get_mongo_db()
    # print(f"inside get_items db: {db}")
    collection = db[collection_name]
    return list(collection.find({'id': id}))


def insert_dummy_data(collection_name: str, id: int=1):
    db = get_mongo_db()
    total_records = 1

    # Build all docs in memory (10k is fine for a single batch)
    docs = [generate_dummy_record(i) for i in range(1, total_records + 1)]

    # Insert in a single run (one insert_many call)
    collection = db[collection_name]
    # result = collection.insert_many(docs)
    # print(f"Inserted {len(result.inserted_ids)} records into '{collection.name}' collection.")
    # print(f"inside get_items db: {db}")
    # collection = db[collection_name]
    msg = f"Inserted 4 records into '{collection.name}' collection."
    return msg





