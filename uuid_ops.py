import uuid


def generate_uuid():
    return str(uuid.uuid4())   # uuid4 = random unique id


def run_menu():
    print("\nGenerate Unique Identifiers:")
    print("\nGenerated UUID:", generate_uuid())

if __name__ == "__main__":
    run_menu()
