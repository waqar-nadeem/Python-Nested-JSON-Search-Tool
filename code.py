import json

def search_nested(data, target_key, results=None):
    if results is None:
        results = []
    if isinstance(data, dict):
        for key, value in data.items():
            if key == target_key:
                results.append(value)
            search_nested(value, target_key, results)
    elif isinstance(data, list):
        for item in data:
            search_nested(item, target_key, results)
    return results

def load_json(file_path):
    with open(file_path, 'r') as f:
        return json.load(f)

def main():
    file_path = input()
    key_to_search = input()
    data = load_json(file_path)
    matches = search_nested(data, key_to_search)
    print(matches)

if __name__ == "__main__":
    main()
