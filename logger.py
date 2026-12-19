import csv
import os
from datetime import datetime


CSV_FILE = "resource_history.csv"


def export_resource(data):

    file_exists = os.path.exists(CSV_FILE)

    with open(CSV_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Waktu",
                "CPU (%)",
                "RAM (%)",
                "Disk (%)"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            data["cpu"],
            data["ram"],
            data["disk"]
        ])
