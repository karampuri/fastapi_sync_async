import random
from faker import Faker
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from pymongo import ASCENDING, DESCENDING

fake = Faker()
def generate_dummy_record(i: int) -> dict:
    """Generate one dummy document."""
    created_days_ago = random.randint(0, 365)
    return {
        "user_id": i,
        "name": fake.name(),
        "email": fake.unique.email(),
        "age": random.randint(18, 65),
        "city": fake.city(),
        "country": fake.country(),
        "is_active": random.choice([True, False]),
        "balance": round(random.uniform(1000, 500000), 2),
        "signup_source": random.choice(["web", "android", "ios", "referral"]),
        "tags": random.sample(
            ["premium", "trial", "churn_risk", "beta_user", "loyal"], 
            k=random.randint(1, 3)
        ),
        "created_at": datetime.utcnow() - timedelta(days=created_days_ago),
        "last_login": datetime.utcnow(),
    }



ALLOWED_FILTER_FIELDS = {"status", "age", "signup_source", "created_at", "email", "tags"}
ALLOWED_SORT_FIELDS = {"created_at", "age", "email", "status"}

# limit protection
MAX_PER_PAGE = 1000


def _sanitize_filters(raw: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Remove fields which are not allowed, and return a Mongo-friendly filter dict.
    Also allows operators ($gte, $lte, $in, $regex, etc.) on allowed fields.
    """
    if not raw:
        return {}
    out = {}
    for k, v in raw.items():
        if k not in ALLOWED_FILTER_FIELDS:
            # ignore unknown filter keys (or raise HTTPException if you prefer)
            continue

        # If value is a dict, we assume it's operator dict like {"$gte": 10}
        if isinstance(v, dict):
            # keep only allowed operators
            allowed_ops = {"$gte", "$lte", "$gt", "$lt", "$in", "$ne", "$regex"}
            op_dict = {op: val for op, val in v.items() if op in allowed_ops}
            if op_dict:
                out[k] = op_dict
        else:
            # direct equality match
            out[k] = v
    return out


def _build_sort_tuple(sort_by: Optional[str], sort_order: str):
    if not sort_by or sort_by not in ALLOWED_SORT_FIELDS:
        return None
    direction = ASCENDING if sort_order == "asc" else DESCENDING
    return (sort_by, direction)

