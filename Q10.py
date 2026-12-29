error_count = 0
warning_count = 0
total_entries = 0

error_messages = {}

with open("application.log", "r") as file:
    for line in file:

        line = line.strip()

        if line:
            total_entries += 1

            if line.startswith("ERROR:"):
                error_count += 1

                message = line.replace("ERROR:", "").strip()

                if message in error_messages:
                    error_messages[message] += 1
                else:
                    error_messages[message] = 1

            elif line.startswith("WARNING:"):
                warning_count += 1

most_frequent_error = ""
max_count = 0

for message, count in error_messages.items():
    if count > max_count:
        max_count = count
        most_frequent_error = message

print("Total entries:", total_entries)
print("ERROR count:", error_count)
print("WARNING count:", warning_count)
print("Most frequent error:", most_frequent_error)
print("Frequency:", max_count)