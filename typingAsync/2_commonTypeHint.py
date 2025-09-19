from typing import List, Dict, Optional

def process_items(items: List[int]) -> int:
    return sum(items)

def get_user_info(user_id: int) -> Dict[str, str]:
    return {"name": "Alice", "city": "Wonderland"}

def find_item(name: str) -> Optional[str]:
    # Returns string or None
    if name == "exists":
        return "Found"
    else:
        return None
