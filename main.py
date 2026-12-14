# At 3% the battery guards the boarding pass while the bag charger sends regards.
from pathlib import Path

LINE = "I'm at 3% keeping your boarding pass alive while the charger in your bag sends its regards."

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
