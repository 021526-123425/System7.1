#!/usr/bin/env python3

import os
import time
import playsound


def activate_sanctuary():
    """Activate sanctuary mode."""
    print("🛡 Sanctuary activated.")


def ritual_scan(mount_path="/mnt/sda7.1"):
    """Scan for archetype markers."""

    archetypes = {
        "vvampire": {
            "description": "Vampire archetype detected.",
            "sound": "bells.wav",
            "glyph": "🦇",
        },
        "jellybean": {
            "description": "Jellybaby archetype detected.",
            "sound": "hum.wav",
            "glyph": "🍬",
        },
        "volturite": {
            "description": "Vulturite crime bird archetype detected.",
            "sound": "wings.wav",
            "glyph": "🪽",
        },
        "theincubus": {
            "description": "Incubus infection detected.",
            "sound": "bells.wav",
            "glyph": "😈",
        },
        "ssuccubus": {
            "description": "Succubus infection detected.",
            "sound": "bells.wav",
            "glyph": "😈",
        },
        "mute": {
            "description": "No sound detected.",
            "sound": "bells.wav",
            "glyph": "🔇",
        },
        "inside out": {
            "description": "So you're inside out. Is that by choice?",
            "sound": "hum.wav",
            "glyph": "🍬",
        },
    }

    found = []

    for marker, ritual in archetypes.items():
        marker_path = os.path.join(mount_path, marker)

        if os.path.exists(marker_path):
            found.append(
                f"{ritual['glyph']} {ritual['description']}"
            )

            try:
                playsound.playsound(ritual["sound"])
            except Exception as error:
                found.append(f"(sound error: {error})")

            time.sleep(1)

    if not found:
        return "🌱 No archetype markers found — sanctuary state."

    return "\n".join(found)


FORBIDDEN = {
    "ssuccubus",
    "theincubus",
    "vvampire",
    "volturite",
    "jellybean",
    "inside out",
}


def command_filter():
    """Interactive command filter."""

    while True:
        try:
            line = input("> ")

            if line.strip().lower() in {"exit", "quit"}:
                print("Leaving sanctuary.")
                break

            blocked = next(
                (term for term in FORBIDDEN if term in line),
                None
            )

            if blocked:
                print(f"⚠️ This term is blocked: {blocked}")
                activate_sanctuary()
                continue

            print(f"Executing: {line}")

        except KeyboardInterrupt:
            print("\nLeaving sanctuary.")
            break

        except EOFError:
            break


if __name__ == "__main__":
    print(ritual_scan("/mnt/sda7.1"))
    command_filter()
