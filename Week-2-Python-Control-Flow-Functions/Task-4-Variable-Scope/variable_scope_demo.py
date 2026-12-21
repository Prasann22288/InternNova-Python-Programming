global_message = "I am a global variable"

def demonstrate_scope():
    local_message = "I am a local variable"
    print("Inside the function:")
    print("Global variable:", global_message)
    print("Local variable:", local_message)

demonstrate_scope()

print("\nOutside the function:")
print("Global variable:", global_message)
