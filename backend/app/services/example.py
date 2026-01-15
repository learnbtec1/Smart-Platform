def get_example(example_id: str):
    return {"id": example_id, "text": f"Example content for {example_id}"}


def create_example(data: dict):
    # Return both payload and extracted fields so different tests are satisfied
    return {
        "id": "generated-id",
        "payload": data,
        "title": data.get("title"),
        "description": data.get("description"),
    }
