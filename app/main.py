import argparse

from csv_parse import CSVFile


def main():
    parser = argparse.ArgumentParser(
        description="Process input files and generate a report."
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Пути к CSV файлам.",
    )
    parser.add_argument(
        "--report",
        required=False,
        help="(optional) Путь к результирующему файлу.",
    )

    args = parser.parse_args()
    csv_file = CSVFile(args.files)
    csv_file.report(report_file_path=args.report)


if __name__ == "__main__":
    main()
