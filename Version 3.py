# Added date formatting
from datetime import datetime

first_name = input("Enter student first name: ").strip()
last_name = input("Enter student last name: ").strip()
section = input("Enter section: ").strip()
event_name = input("Enter event name: ").strip()
event_year = int(input("Enter event year: ").strip())
event_month = int(input("Enter event month: ").strip())
event_day = int(input("Enter event day: ").strip())

# Combined and formatted the full name
full_name = first_name + " " + last_name
proper_name = full_name.title()
name_code = full_name.upper()

# Formatted the section and event name
section_name = section.upper()
clean_event = event_name.title()

# Formatted the event date
event_date = datetime(event_year, event_month, event_day)
readable_date = event_date.strftime("%B ") + str(event_date.day) + event_date.strftime(", %Y")

# Display the final formatted output
print("\nStudent Event Registration Summary")
print("Name:", proper_name)
print("Name Code:", name_code)
print("Section:", section_name)
print("Event:", clean_event)
print("Event Date:", readable_date)
print("Language Used: Python")
print("String Feature Used: strip(), title(), upper()")
print("Date/Time Feature Used: datetime")
print("\nRegistration record created successfully.")
