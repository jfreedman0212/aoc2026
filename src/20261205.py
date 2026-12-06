import re
from sys import stdin


class MicrowaveButton:
    def update(self, microwave_display: str) -> str:
        raise NotImplemented("Must implement this!")


class AppendValue(MicrowaveButton):
    def __init__(self, value: str):
        self.value = value

    def update(self, microwave_display: str) -> str:
        if microwave_display == "0":
            return self.value
        return microwave_display + self.value

    def __str__(self) -> str:
        return f"[{self.value}]"


class MultiplyValue(MicrowaveButton):
    def __init__(self, value: int):
        self.value = value

    def update(self, microwave_display: str) -> str:
        return str(int(microwave_display) * self.value)

    def __str__(self) -> str:
        return f"[*{self.value}]"


class DivideValue(MicrowaveButton):
    def __init__(self, value: int):
        self.value = value

    def update(self, microwave_display: str) -> str:
        return str(int(microwave_display) // self.value)

    def __str__(self) -> str:
        return f"[/{self.value}]"


class ReplaceValue(MicrowaveButton):
    def __init__(self, search: str, replace: str):
        self.search = search
        self.replace = replace

    def update(self, microwave_display: str) -> str:
        return microwave_display.replace(self.search, self.replace)

    def __str__(self) -> str:
        return f"[{self.search}->{self.replace}]"


class ConvertToOctal(MicrowaveButton):
    def update(self, microwave_display: str) -> str:
        return "%o" % int(microwave_display)

    def __str__(self) -> str:
        return "[oct]"


class Backspace(MicrowaveButton):
    def update(self, microwave_display: str) -> str:
        if len(microwave_display) == 1:
            return "0"
        return microwave_display[:-1]

    def __str__(self) -> str:
        return "[bksp]"


buttons: list[MicrowaveButton] = []
for raw_button in stdin.read().strip().split(" "):
    # this makes the extraction of the value easier
    raw_button = raw_button.replace("[", "").replace("]", "")
    if raw_button == "oct":
        buttons.append(ConvertToOctal())
    elif raw_button == "bksp":
        buttons.append(Backspace())
        continue
    elif re.match("^[0-9]+$", raw_button):
        buttons.append(AppendValue(raw_button))
    elif re.match("^\\*[0-9]+$", raw_button):
        raw_button = raw_button.replace("*", "")
        buttons.append(MultiplyValue(int(raw_button)))
    elif re.match("^/[0-9]+$", raw_button):
        raw_button = raw_button.replace("/", "")
        buttons.append(DivideValue(int(raw_button)))
    elif re.match("^[0-9]+->[0-9]+$", raw_button):
        search, replace = raw_button.split("->")
        buttons.append(ReplaceValue(search, replace))
    else:
        raise Exception(f"Unexpected button: [{raw_button}]")


seen_numbers_stack = ["0"]
seen_numbers = {"0"}

for i in range(3):
    seen_this_iteration = []

    while seen_numbers_stack:
        top_of_stack = seen_numbers_stack.pop()
        for button in buttons:
            result = button.update(top_of_stack)
            if result in seen_numbers:
                continue
            seen_this_iteration.append(result)
            seen_numbers.add(result)

    seen_numbers_stack.extend(seen_this_iteration)

print("Part 1 Answer =", sum(int(x) for x in seen_numbers))

# part 2

seen_numbers_stack = ["0"]
seen_numbers = {"0"}

while seen_numbers_stack:
    top_of_stack = seen_numbers_stack.pop()
    for button in buttons:
        result = button.update(top_of_stack)
        if result in seen_numbers or len(result) >= 5:
            continue
        seen_numbers_stack.append(result)
        seen_numbers.add(result)

print("Part 2 Answer =", sum(int(x) for x in seen_numbers))
