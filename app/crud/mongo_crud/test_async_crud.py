from bson import ObjectId
from typing import Optional, Dict, Any
from app.database import async_mongo_db
import inspect
from app.core.utility import _sanitize_filters, _build_sort_tuple


# # Async functionalities
# def get_source_data(source_name):
#     db = get_mongo_db()
#     collection = db['dummy_data']
#     result = collection.find({'signup_source': source_name})
#     return result


def convert_mongo_value(value):
    """Recursively convert MongoDB values (ObjectId, dict, list)."""
    
    if isinstance(value, ObjectId):
        return str(value)

    elif isinstance(value, dict):
        return {k: convert_mongo_value(v) for k, v in value.items()}

    elif isinstance(value, list):
        return [convert_mongo_value(v) for v in value]

    else:
        return value
    
COLLECTION = 'dummy_data'

# async def get_source_data(source_name: str):
#     print(f"source_name: {source_name}")
#     async_db = async_mongo_db()
#     # print(f"async_db: {async_db}")
#     # if not ObjectId.is_valid(user_id):
#     #     return None
#     rs = async_db[COLLECTION].find({"signup_source": source_name})
#     values = await rs.to_list()
#     dd = [convert_mongo_value(i) for i in values]
#     return dd

async def get_source_data(
    source_name: str,
    page: int = 1,
    per_page: int = 50,
    sort_by: Optional[str] = None,
    sort_order: str = "desc",
    extra_filters: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Returns:
    {
      "meta": {"total": int, "page": int, "per_page": int, "total_pages": int},
      "data": [ ... converted docs ... ]
    }
    """
    # get DB (handle if async_mongo_db() is coroutine)
    async_db = async_mongo_db()
    if inspect.isawaitable(async_db):
        async_db = await async_db

    # enforce max per-page
    # per_page = max(1, min(per_page, MAX_PER_PAGE))
    per_page = max(1, min(per_page, 100))
    skip = (page - 1) * per_page

    # Base query includes signup_source
    query = {"signup_source": source_name}

    # Sanitize & merge extra filters
    safe_filters = _sanitize_filters(extra_filters)
    if safe_filters:
        query.update(safe_filters)

    # Build count (total matching documents)
    total = await async_db[COLLECTION].count_documents(query)

    # Build find cursor with skip, limit, sort
    cursor = async_db[COLLECTION].find(query)
    sort_tuple = _build_sort_tuple(sort_by, sort_order)
    if sort_tuple:
        cursor = cursor.sort([sort_tuple])
    cursor = cursor.skip(skip).limit(per_page)

    # Fetch documents (await to_list with per_page length)
    docs = await cursor.to_list(length=per_page)

    # Convert ObjectId and nested types to JSON-safe values
    clean_docs = [convert_mongo_value(d) for d in docs]

    total_pages = (total + per_page - 1) // per_page if total else 0

    return {
        "meta": {
            "total": total,
            "page": page,
            "per_page": per_page,
            "total_pages": total_pages,
        },
        "data": clean_docs,
    }