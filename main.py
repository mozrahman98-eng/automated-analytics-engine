print("Analytics Engine Started Successful!")

from src.ingestion.csv_reader import read_csv_file


def main():
    file_path = "data/customers.csv"

    df = read_csv_file(file_path)

    if df is not None:
        print("\nFirst 5 rows:")
        print(df.head())


if __name__ == "__main__":
    main()