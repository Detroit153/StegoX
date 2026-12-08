
message = input("Enter a message: ")

# Convert text into bytes using UTF-8
message_bytes = message.encode("utf-8")

print("\nOriginal message:", message)
print("Encoded bytes:", message_bytes)

# Convert every byte into 8-bit binary
binary_message = ""

for byte in message_bytes:
    binary_message += format(byte, "08b")

print("Binary message:", binary_message)

# Convert binary back into bytes
reconstructed_bytes = bytearray()

for i in range(0, len(binary_message), 8):
    byte = binary_message[i:i+8]
    decimal_value = int(byte, 2)
    reconstructed_bytes.append(decimal_value)

# Decode bytes back into text
reconstructed_message = reconstructed_bytes.decode("utf-8")

print("Decoded message:", reconstructed_message)
