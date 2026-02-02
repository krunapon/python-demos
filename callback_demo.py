# Python: passing a function to another function
def parent_handler(value):
    print(f"Child sent: {value}")


def child_action(callback):
    callback(True)  # Notify parent


child_action(parent_handler)  # Output: Child sent: True
