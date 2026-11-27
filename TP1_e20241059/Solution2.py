def convert_time(total_seconds):
    hours = total_seconds // 3600
    remaining = total_seconds % 3600
    minutes = remaining // 60
    seconds = remaining % 60
    print(f"{total_seconds} seconds = {hours} h {minutes} min {seconds} s")
    rebuilt = hours * 3600 + minutes * 60 + seconds
    print(f"Check: {rebuilt == total_seconds}")

convert_time(9875)
for test_sec in (3600, 59, 86399):
    convert_time(test_sec)