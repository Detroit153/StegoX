
import struct

# Unique identifier for StegoX payloads
MAGIC = b"STGX"

# Current payload format version
VERSION = 1

# Payload types
TEXT = 0
FILE = 1

# Header structure:
# 4 bytes: Magic
# 1 byte: Version
# 1 byte: Payload type
# 4 bytes: Payload length
HEADER_FORMAT = ">4sBBI"

HEADER_SIZE = struct.calcsize(HEADER_FORMAT)


def build_packet(payload, payload_type):
    """Combine header and payload into one byte sequence."""

    if payload_type not in (TEXT, FILE):
        raise ValueError("Unsupported payload type")

    if len(payload) > 0xFFFFFFFF:
        raise ValueError("Payload is too large")

    header = struct.pack(
        HEADER_FORMAT,
        MAGIC,
        VERSION,
        payload_type,
        len(payload)
    )

    return header + payload


def parse_packet(packet):
    """Read and validate a StegoX packet."""

    if len(packet) < HEADER_SIZE:
        raise ValueError("Incomplete payload header")

    magic, version, payload_type, length = struct.unpack(
        HEADER_FORMAT,
        packet[:HEADER_SIZE]
    )

    if magic != MAGIC:
        raise ValueError("Not a StegoX payload")

    if version != VERSION:
        raise ValueError("Unsupported payload version")

    if payload_type not in (TEXT, FILE):
        raise ValueError("Unknown payload type")

    payload = packet[HEADER_SIZE:]

    if len(payload) != length:
        raise ValueError("Payload length mismatch")

    return payload_type, payload
