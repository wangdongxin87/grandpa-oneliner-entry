"""Grandpa's funniest one-liner.

Built 2026-12-21 under the three-stage playbook: concrete
premise (name/number/time), irreversible consequence already
happened, third-party intervention or re-framing, one quoted
line, 120-150 chars, 2-4 short sentences, genuine grandpa text
voice (plain words, small domestic disaster, no slang).

Fifteen candidates, eliminated pairwise:
1. back in my day we walked (no premise, no consequence)
2. I am not old, I am vintage (slogan, no scene)
3. texted Emma 'call me', she called 911, firefighters
   eating my toast (strong, toast beat is soft)
4. told Leo Wi-Fi was 'in the walls', he drilled three
   holes, mother took his drill and my remote (winner)
5. nap at 2, woke at 5, dinner was breakfast (no third party)
6. $3 soup, told the waiter 'keep the change', he kept
   the soup too (consequence reversible)
7. hearing aid heard the neighbour's TV at 9 (no result)
8. I waved at a bus at 7:40, it stopped, now I owe
   the driver a story (weak irreversibility)
9. put glasses in the fridge at 8, found butter on
   my nose at 9 (no third party, no quote)
10. told Sam the car 'runs on hope', he pushed it
    two blocks before his wife called a tow truck (close)
11. thermostat war: set 74, your mother set 68, the
    dog moved in with the neighbours (no quote)
12. I said 'five more minutes' in 2019 (no scene)
13. printed the whole internet at 6 a.m., 400 pages,
    librarian banned my card (close, premise heavy)
14. dentures in the soup at noon, grandson fished
    them out with my own spoon (gross, no quote)
15. I hid the remote from myself at 7, found it in
    my shoe at 9, your mother hid both shoes (close)

Winner 4 beats 3 and 10: the drilled holes cannot be
undrilled, the quoted grandpa logic ('in the walls') is
the cause, and mother confiscating both drill and remote
punishes grandpa too, which is the re-frame.
"""

import os

LINE = (
    "I told Leo at 7:15 this morning the Wi-Fi was 'in the walls'. "
    "He drilled three holes before your mother confiscated his "
    "drill and my TV remote."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    assert 120 <= len(line) <= 150, f"{len(line)} chars outside 120-150"
    assert "\n" not in line, "entry must stay on a single line"
    assert "Leo" in line and "7:15" in line, "premise needs name+time"
    assert "drilled three holes" in line, "consequence irreversible"
    assert "'in the walls'" in line, "one quoted line required"
    assert line.endswith("my TV remote."), "end on the re-frame"


def main() -> None:
    line = " ".join(LINE.split())
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
