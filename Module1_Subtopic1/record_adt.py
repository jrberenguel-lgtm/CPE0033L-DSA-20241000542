
"""
PSEUDOCODE

START
    IF the internal data list is empty then
        return average and maximum as None
    END IF

    calculate the sum of all stored records
    calculate average = sum / number of records
    find the maximum value in the data list

    CREATE average and maximum
    RETURN the entire dictionary
END
"""

class LabGearADT:

    def __init__(self, full_name, student_id, capacity):
        self._data = []
        self._capacity = capacity
        self.student_id = str(student_id)
        self.full_name = full_name

    def initialize(self):
        # Verified: Resets the internal list while preserving capacity.
        self._data = []

    def insert_record(self, value):
        # Verified: Prevents insertion when the fixed capacity is reached.
        if len(self._data) < self._capacity:
            self._data.append(value)
            print(f"Record inserted: {value}")
        else:
            print(
                "OVERFLOW: Maximum record capacity reached. "
                "Cannot insert additional record."
            )

    def compute_refined_metric(self):
        # Verified: Handles empty data to prevent division by zero.
        if not self._data:
            return {
                "average": None,
                "maximum": None
            }

        total = sum(self._data)
        average = total / len(self._data)
        maximum = max(self._data)

        return {
            "average": average,
            "maximum": maximum
        }

    def display_all(self):
        # Data checksum required by the activity.
        data_checksum = sum(self._data) % 97

        # ID digit checksum: sum of ID digits modulo 97.
        # Confirm this convention with your instructor because
        # the activity does not specify the ID checksum formula.
        id_checksum = sum(
            int(digit) for digit in self.student_id
        ) % 97

        print("\n========== LAB GEAR RECORDS ==========")
        print(f"Full Name: {self.full_name}")
        print(f"Student ID: {self.student_id}")
        print(f"Student ID Checksum: {id_checksum}")
        print(f"Data Checksum: {data_checksum}")
        print(f"Stored Records: {self._data}")
        print(f"Total Records: {len(self._data)}")
        print(f"Maximum Capacity: {self._capacity}")
        print("======================================")
