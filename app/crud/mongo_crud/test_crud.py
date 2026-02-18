from ...database import get_mongo_db
from app.core.utility import generate_dummy_record
def get_source_data(source_name):
    db = get_mongo_db()
    collection = db['dummy_data']
    result = collection.find({'signup_source': source_name})
    return result

