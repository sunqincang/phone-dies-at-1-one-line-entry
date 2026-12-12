import os

# One fixed phone-at-1% joke, written byte-for-byte: the phone's farewell
# tour, dimming the screen and killing the Wi-Fi mid-goodbye-text.
line = "At 1%, my phone went full drama queen: dimmed the screen, killed the Wi-Fi, and let me type my goodbye text one letter per second."

# No trailing newline: the gate counts the file's characters (1 to 140),
# so the program writes exactly the line, nothing more. The line is 130
# characters: the panic is lived-in (dimming screen, dead Wi-Fi) and the
# turn lands on the one-letter-per-second goodbye text.

# The harness runs the entry with /output as its output directory; honor
# MAKEFUN_OUTPUT_DIR when the runner sets one, otherwise use /output.
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
