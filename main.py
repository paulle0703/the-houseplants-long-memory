"""Houseplant's Long Memory — one-line note from a neglected houseplant.

Chosen entry (D, 94 chars, 96 bytes): the plant's lowest leaf gave up this
morning, answered with textbook polite disappointment. One sentence, one
concrete plant-life detail, no explanation of the joke.

Score levels were defined BEFORE drafting (5 = best per criterion):
- C1 plant speaking to the forgetful owner, passive-aggressive, clearly about
  neglect: 5 = unmistakably the plant to its owner about being left unwatered.
- C2 courtesy / backhanded concern / polite disappointment, no open complaint:
  5 = the sting lands entirely through politeness, no complaint words at all.
- C3 one concrete plant-life detail: 5 = vivid, specific, physical detail.
- C4 single line, no setup, no explanation: 5 = one clean sentence.
- C5 the plant's own weary, pointed voice: 5 = unmistakably the plant
  speaking first-person, no human narrator.

Per-criterion table (max 25), scored before choosing:
| # | C1 | C2 | C3 | C4 | C5 | Total | Note |
| A "No rush — my leaves have only been drooping since Tuesday, and the soil has learned to miss you all on its own." (111) | 5 | 4 | 5 | 4 | 5 | 23 | Two vivid details, but baggy second clause. |
| B "Thank you for the sunlight — it pairs beautifully with three weeks of thirst." (77) | 5 | 5 | 3 | 5 | 4 | 22 | Pure courtesy, but "thirst" is a state, not a physical detail. |
| C "I've taken to drinking the condensation off the window — do let me know if the watering can is still on speaking terms with us." (127) | 4 | 4 | 5 | 3 | 3 | 19 | Two joke beats; witty human voice, not weary plant. |
| D "My lowest leaf gave up this morning, but please — don't rearrange your schedule on my account." (94) | 5 | 5 | 5 | 5 | 5 | 25 | CHOSEN. |
| E "The soil cracked again today, but I understand — some of us simply have fuller calendars than others." (101) | 5 | 4 | 5 | 5 | 4 | 23 | "Fuller calendars" is a human-office phrase in the plant's mouth. |

Ranking: D (25) > E (23) = A (23) > B (22) > C (19). Tie E vs A at 23:
first differing criterion is C4 (E 5, A 4), so E takes second.
"""

ENTRY = "My lowest leaf gave up this morning, but please \u2014 don't rearrange your schedule on my account."


def check_entry(text: str) -> None:
    """Gate self-check: raise ValueError (and write nothing) on violation."""
    text.encode("utf-8")  # must be UTF-8 encodable
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with a period")


def main() -> None:
    check_entry(ENTRY)
    with open("/output/entry.txt", "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
