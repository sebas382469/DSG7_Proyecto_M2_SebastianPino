from tasks.extract import extract
from tasks.transform import transform
from tasks.load import load


def main():
    data = extract()
    print(f"Se extrajeron {len(data)} registros desde la API.")

    data_transform = transform(data)
    print(f"Se transformaron {len(data_transform)} registros.")

    resultado = load(data_transform)
    print(f"Se insertaron {resultado} registros en la base de datos.")


if __name__ == "__main__":
    main()