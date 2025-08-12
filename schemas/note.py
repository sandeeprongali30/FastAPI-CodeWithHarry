def noteEntity(item) -> dict:
    return {
        "id": str(item["_id"]),
        "noteTitle": item["noteTitle"],
        "noteDesc": item["noteDesc"],
        "important": item["important"]
    }

def notesEntity(items) -> list:
    return [noteEntity(item) for item in items]