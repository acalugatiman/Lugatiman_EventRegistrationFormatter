# Added string formatting
first_name = input("Enter student first name: ").strip()
last_name = input("Enter student last name: ").strip()
section = input("Enter section: ").strip()
event_name = input("Enter event name: ").strip()
event_year = input("Enter event year: ").strip()
event_month = input("Enter event month: ").strip()
event_day = input("Enter event day: ").strip()

# Combined and formatted the full name
full_name = first_name + " " + last_name
proper_name = full_name.title()
name_code = full_name.upper()

# Formatted the section and event name
section_name = section.upper()
clean_event = event_name.title()

# Display formatted output
print("\nStudent Event Registration Summary")
print("Name:", proper_name)
print("Name Code:", name_code)
print("Section:", section_name)
print("Event:", clean_event)
print("Event Date:", event_month + "/" + event_day + "/" + event_year)
print("Language Used: Python")
print("String Feature Used: strip(), title(), upper()")
