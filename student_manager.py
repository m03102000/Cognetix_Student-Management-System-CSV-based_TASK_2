import csv
import os

FILE_NAME = "students.csv"
FIELDNAMES = ["student_id", "name", "age", "course"]

def ensure_csv_exists():
    """Create CSV with headers if it doesn't exist."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()

def load_students():
    """Load all student records as a list of dicts."""
    ensure_csv_exists()
    with open(FILE_NAME, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)

def save_students(rows):
    """Overwrite CSV with given rows."""
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)

def is_valid_id(sid):
    return sid.isdigit() and len(sid) > 0  # only digits

def is_valid_name(name):
    return len(name.strip()) >= 2

def is_valid_age(age_str):
    if not age_str.isdigit():
        return False
    age = int(age_str)
    return 3 <= age <= 120  # simple sanity range

def is_valid_course(course):
    return len(course.strip()) >= 2

def id_exists(sid, rows):
    for r in rows:
        if r["student_id"] == sid:
            return True
    return False

def add_student():
    print("\n--- Add Student ---")
    sid = input("Enter Student ID (digits only): ").strip()
    name = input("Enter Name: ").strip()
    age_str = input("Enter Age: ").strip()
    course = input("Enter Course: ").strip()

    # Validation
    if not is_valid_id(sid):
        print("❌ Invalid ID. Use digits only.")
        return
    if not is_valid_name(name):
        print("❌ Invalid Name. Use at least 2 letters.")
        return
    if not is_valid_age(age_str):
        print("❌ Invalid Age. Enter a number between 3 and 120.")
        return
    if not is_valid_course(course):
        print("❌ Invalid Course. Use at least 2 letters.")
        return

    rows = load_students()
    if id_exists(sid, rows):
        print("❌ Duplicate ID. A student with this ID already exists.")
        return

    rows.append({
        "student_id": sid,
        "name": name,
        "age": age_str,
        "course": course
    })
    save_students(rows)
    print(f"✅ Student added: {sid} - {name}")

def search_student():
    print("\n--- Search Student ---")
    print("1) Search by ID")
    print("2) Search by Name (partial match)")
    choice = input("Choose (1-2): ").strip()

    rows = load_students()

    if choice == "1":
        sid = input("Enter Student ID: ").strip()
        found = [r for r in rows if r["student_id"] == sid]
    elif choice == "2":
        key = input("Enter name or part of name: ").strip().lower()
        found = [r for r in rows if key in r["name"].lower()]
    else:
        print("❌ Invalid choice.")
        return

    if not found:
        print("ℹ️ No records found.")
        return

    print("\nResults:")
    for r in found:
        print(f"- ID: {r['student_id']}, Name: {r['name']}, Age: {r['age']}, Course: {r['course']}")

def delete_student():
    print("\n--- Delete Student ---")
    sid = input("Enter Student ID to delete: ").strip()
    rows = load_students()

    # Check if exists
    before = len(rows)
    rows = [r for r in rows if r["student_id"] != sid]
    after = len(rows)

    if after == before:
        print("ℹ️ No student with that ID.")
        return

    save_students(rows)
    print(f"🗑️ Deleted student with ID {sid}")

def list_students():
    print("\n--- All Students ---")
    rows = load_students()
    if not rows:
        print("(No records yet)")
        return
    for r in rows:
        print(f"- ID: {r['student_id']}, Name: {r['name']}, Age: {r['age']}, Course: {r['course']}")

def main():
    ensure_csv_exists()
    while True:
        print("\n========== STUDENT MANAGEMENT ==========")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Delete Student")
        print("4. List All Students")
        print("5. Exit")
        print("========================================")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            search_student()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            list_students()
        elif choice == "5":
            print("👋 Exiting. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Enter 1-5.")

if __name__ == "__main__":
    main()
