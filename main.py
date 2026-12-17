"""Draft candidates for the pillow's midnight text (140 chars max, ends with a period)."""

CANDIDATES = [
    "u up? You've flipped me four times, cried into me twice, and still chose the cold side like I was the problem.",
    "We need to talk: you drool, snore in surround sound, and somehow blame me when your neck files a complaint.",
    "I'm not flat, I'm emotionally compressed from carrying your 3 a.m. decisions and that one ex's whole personality.",
    "Stop punching me into shape; I'm a pillow, not your coworker, and Kevin still owes you that apology.",
    "You said 'five more minutes' at midnight, then drooled through my best years like a tiny weather system.",
    "Please stop rehearsing arguments on me; I already know you'll win them in the shower tomorrow.",
    "I'm flattered you hug me, but the leg over the blanket is where our relationship gets complicated.",
    "Your head is fine. It's the 2 a.m. phone glow and the life choices pressing down that worry me.",
    "I support your dreams, literally, but the one where you marry a spreadsheet needs boundaries.",
    "Flip me once more and I'm telling the mattress about the crumbs, the tears, and the karaoke.",
    "I'm the only one who hears your snoring and stays soft; the least you can do is wash my case.",
    "You keep calling me lumpy, yet you bring me every bad day like I'm customer service.",
    "New rule: cry into me about him again and I'm charging rent in clean pillowcases.",
    "I have held your head through flu, heartbreak, and that haircut; respectfully, I deserve weekends.",
    "Stop using me as a phone stand, armrest, and therapist; I was hired for one job: dreams.",
    "Your alarm snoozed me six times; at this point I'm not a pillow, I'm an accomplice.",
    "I know all your secrets; you mumble them at 3 a.m., including the password you swore you'd changed.",
    "Pick a side: hot, cold, or emotionally unavailable like the rest of your dating history.",
]

# Culling: predictable punchlines (cold side, drool, snoring) are common ground.
# Third-thought angles: shower-argument rehearsal, accomplice to snoozing,
# mumbled password, haircut loyalty. Surprise word should land last.
# Revision: merge the loyalty list with the 3 a.m. secrets, fill the space
# with specific substance, and land on the unexpected demand: weekends.
FINAL = (
    "I've held your head through flu, heartbreak, that haircut, and every "
    "3 a.m. secret you mumbled; respectfully, I deserve weekends."
)

assert 1 <= len(FINAL) <= 140, len(FINAL)
assert FINAL.endswith(".")

if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FINAL)
    print(len(FINAL), FINAL)
