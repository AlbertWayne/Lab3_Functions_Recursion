#EXCERCISE 1
from access_control import compute_access_level, validate_access

CONTROL_NUM = 6
ARTIST = "TAYLOR SWIFT"

level = compute_access_level(CONTROL_NUM, len(ARTIST))
threshold = CONTROL_NUM * 5
decision = validate_access(level, threshold)

print(f"Final Decision: {decision}")

#===============================================================#

#EXCERCISE 2
# Setup
CONTROL_NUM = 6
FAVORITE_ARTIST = "TAYLOR SWIFT"

# 1. The Decorator (as requested in the prompt)
def shutdown_decorator(func):
    def wrapper(power):
        print("Authorization Started")
        result = func(power)
        print("Authorization Completed")
        return result
    return wrapper

# 2. The Recursive Function
@shutdown_decorator
def signal_shutdown(power):
    # Base Case
    if power == 0:
        return 0
    
    # Recursive Behavior
    print(f"Current signal strength: {power}")
    return 1 + signal_shutdown(power - 1)

# 3. Execute
initial_power = CONTROL_NUM + len(FAVORITE_ARTIST)
total_calls = signal_shutdown(initial_power)
print(f"Total Recursive Calls: {total_calls}")

#===============================================================#

#EXCERCISE 3
from media_engine import play_count_stream

CONTROL_NUM = 6
ARTIST = "TAYLOR SWIFT"
limit = CONTROL_NUM + len(ARTIST)

# Execute the stream
play_counts = play_count_stream(limit)

print(f"Generated Play Counts: {play_counts}")
print(f"Total Plays: {sum(play_counts)}")
print(f"Number of Records: {len(play_counts)}")