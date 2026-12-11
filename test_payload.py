
from stego.payload import (
    build_packet,
    parse_packet,
    TEXT,
    FILE
)

# Test 1: Text payload
message = "Hello StegoX!"
data = message.encode("utf-8")

packet = build_packet(data, TEXT)

payload_type, extracted = parse_packet(packet)

print("Type:", payload_type)
print("Message:", extracted.decode("utf-8"))

# Test 2: File-like binary payload
file_data = bytes([10, 20, 30, 255])

packet = build_packet(file_data, FILE)

payload_type, extracted = parse_packet(packet)

print("File type:", payload_type)
print("File data:", extracted)

# Test 3: Header size
print("Header size:", len(packet) - len(file_data))
