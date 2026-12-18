from bmi_record import BMIRecord

# Manager class: handles a list of BMI records, provides add / find / remove features
class BMIManager:
    def __init__(self, title: str):
        self.__title = title
        self.__records = []

    def get_title(self) -> str:
        return self.__title

    # Return full list of all records
    def get_all_records(self) -> list:
        return self.__records

    # Add a new record, only accept BMIRecord type
    def add_record(self, record: BMIRecord) -> bool:
        if not isinstance(record, BMIRecord):
            raise TypeError("Must add a BMIRecord object")
        self.__records.append(record)
        return True

    # Case-insensitive search, return record object or None
    def find_by_name(self, name: str) -> BMIRecord | None:
        name = name.strip().lower()
        for record in self.__records:
            if record.get_name().lower() == name:
                return record
        return None

    # Remove by name, reuse find logic to avoid duplicate code
    def remove_record(self, name: str) -> bool:
        record = self.find_by_name(name)
        if record:
            self.__records.remove(record)
            return True
        return False

    # Print all records with index numbers
    def display_all(self):
        if not self.__records:
            print("No records found.")
            return
        print(f"\n--- {self.__title} ---")
        for index, record in enumerate(self.__records, 1):
            print(f"[{index}] {record}")
        print(f"Total: {len(self.__records)} record(s)")

    # Update an existing record by name, return True if successful
    def edit_record(self, name: str, new_height: float = None, new_weight: float = None, new_name: str = None) -> bool:
        record = self.find_by_name(name)
        if not record:
            return False
        if new_name is not None:
            record.set_name(new_name)
        if new_height is not None:
            record.set_height(new_height)
        if new_weight is not None:
            record.set_weight(new_weight)
        return True
