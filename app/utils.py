from bson import ObjectId
from typing import Any, Optional, Dict
from datetime import datetime

def to_object_id(_id: str) -> ObjectId:
    try:
        return ObjectId(_id)
    except Exception as e:
        raise ValueError(f"Invalid ObjectId: {_id}") from e

def obj_or_none(value: Optional[str]) -> Optional[ObjectId]:
    if value is None:
        return None
    return to_object_id(value)

def serialize_doc(doc: Dict[str, Any]) -> Dict[str, Any]:
    if doc is None:
        return None
    out = {**doc}
    _id = out.pop("_id", None)
    if _id is not None:
        out["id"] = str(_id)
    for k, v in list(out.items()):
        if isinstance(v, ObjectId):
            out[k] = str(v)
        if isinstance(v, datetime):
            out[k] = v.isoformat()
    return out
