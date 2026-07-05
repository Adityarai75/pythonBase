from datetime import datetime, timedelta
from plyer import notification

# Function to add a reminder
def add_reminder():
    task = input("Enter the task: ")
    date_str = input("Enter the date (YYYY-MM-DD): ")
    time_str = input("Enter the time (HH:MM): ")

    # Convert input strings to datetime objects
    datetime_str = f"{date_str} {time_str}"
    reminder_date = datetime.strptime(datetime_str, "%Y-%m-%d %H:%M")

    reminders.append({"task": task, "date": reminder_date})

# Function to check and trigger reminders
def check_reminders(current_time):
    for reminder in reminders:
        if reminder["date"] <= current_time:
            notify(reminder['task'])
            reminders.remove(reminder)

# Function to display notification
def notify(message):
    notification.notify(
        title='Reminder',
        message=message,
        app_icon=None,
        timeout=10
    )

# List to store reminders
reminders = []

# Main loop for the reminder application
while True:
    choice = input("\nEnter 1 to add a reminder, 2 to check for reminders, or q to quit: ")

    if choice == '1':
        add_reminder()
    elif choice == '2':
        current_time = datetime.now()
        check_reminders(current_time)
    elif choice.lower() == 'q':
        break
    else:
        print("Invalid choice. Please try again.")
    except hash<h1!>
ImportWarning
