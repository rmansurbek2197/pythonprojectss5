import csv
import io

class CSVParser:
    def __init__(self, delimiter=','):
        self.delimiter = delimiter

    def parse(self, stream):
        reader = csv.reader(stream, delimiter=self.delimiter)
        for row in reader:
            yield row

class CSVStreamWriter:
    def __init__(self, stream, delimiter=','):
        self.stream = stream
        self.delimiter = delimiter
        self.writer = csv.writer(stream, delimiter=self.delimiter)

    def write(self, row):
        self.writer.writerow(row)

    def flush(self):
        self.stream.flush()

def parse_csv(stream):
    parser = CSVParser()
    return parser.parse(stream)

def write_csv(stream, rows):
    writer = CSVStreamWriter(stream)
    for row in rows:
        writer.write(row)
    writer.flush()

def main():
    csv_stream = io.StringIO("name,age\nJohn,25\nAlice,30")
    for row in parse_csv(csv_stream):
        print(row)
    rows = [["John", 25], ["Alice", 30]]
    csv_stream = io.StringIO()
    write_csv(csv_stream, rows)
    print(csv_stream.getvalue())

if __name__ == "__main__":
    main()

class CSVParserWithErrorHandling:
    def __init__(self, delimiter=','):
        self.delimiter = delimiter

    def parse(self, stream):
        try:
            reader = csv.reader(stream, delimiter=self.delimiter)
            for row in reader:
                yield row
        except csv.Error as e:
            print(f"CSV parsing error: {e}")

def parse_csv_with_error_handling(stream):
    parser = CSVParserWithErrorHandling()
    return parser.parse(stream)

def main_with_error_handling():
    csv_stream = io.StringIO("name,age\nJohn,25\nAlice,30")
    for row in parse_csv_with_error_handling(csv_stream):
        print(row)
    rows = [["John", 25], ["Alice", 30]]
    csv_stream = io.StringIO()
    write_csv(csv_stream, rows)
    print(csv_stream.getvalue())

if __name__ == "__main__":
    main_with_error_handling()