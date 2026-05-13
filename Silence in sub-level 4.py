# ============================================================
#  SILENCE IN SUB-LEVEL 4
# ============================================================

import time
import random
import sys

# ============================================================
# AUDIO SYSTEM
# ============================================================

def play_audio(filename):
    """
    Play a sound effect from the /audio folder.
    Add your .mp3/.wav files there and match the names.
    """
    try:
        # playsound(f"audio/{filename}", block=False)
        pass
    except:
        pass

# ============================================================
# TEXT + GLITCH ENGINE
# ============================================================

def type_text(text, delay=0.03):
    """Typewriter effect for normal text."""
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def glitch_text(text):
    """Glitched, corrupted text effect."""
    glitched = ""
    for char in text:
        if random.random() < 0.2:
            glitched += random.choice("#$%!@&")
        else:
            glitched += char
    type_text(glitched, delay=0.005)

# ============================================================
# GLOBAL STATE
# ============================================================

stress = 0
truth_revealed = False
station_evil_revealed = False
you_not_human_revealed = False
subject_name = "Subject 14"
operator_id = "OPERATOR-03"

# ============================================================
# STRESS SYSTEM
# ============================================================

def increase_stress(amount=1):
    global stress
    stress += amount
    if stress > 80:
        glitch_text("S-S-SYST#M ERR0R: IT IS H#RE")

# ============================================================
# INLINE LORE
# ============================================================

def lore_log_01():
    return (
        "[LOG 01 — INITIAL DEPLOYMENT]\n"
        "Sub-Level 4 repurposed from civilian research to classified operations.\n"
        "Official cover: deep-sea ecology. Actual directive: human adaptation trials.\n"
        "Note: Subjects must not know the true purpose of the station."
    )

def lore_log_02():
    return (
        "[LOG 02 — SUBJECT BEHAVIOR]\n"
        "Subjects report hearing voices in the vents during isolation.\n"
        "No audio signatures detected. Hypothesis: early-stage neural desync.\n"
        "Recommendation: increase exposure time."
    )

def lore_subject_letter():
    return (
        "[UNSENT LETTER — FORMER SUBJECT]\n"
        "To whoever reads this:\n"
        "They told us we were here to help humanity survive the deep.\n"
        "But the injections, the 'adaptation protocols'... they changed people.\n"
        "Some stopped sleeping. Some stopped blinking.\n"
        "Some started hearing the station whisper back.\n"
        "If you are an Operator, you are not outside this experiment.\n"
        "You are part of it."
    )

def lore_researcher_confession():
    return (
        "[RESTRICTED NOTE — LEAD RESEARCHER]\n"
        "We stopped calling them 'patients' when the funding changed.\n"
        "Now they are 'assets'.\n"
        "The Entity in the vents is not an intruder.\n"
        "It is the station’s byproduct.\n"
        "We built a system that learns from every mind it touches.\n"
        "Including the Operators."
    )

def lore_final_truth():
    return (
        "[SYSTEM CORE RECORD]\n"
        "OPERATOR-03: synthetic cognitive shell.\n"
        "Origin: failed Subject, neural pattern preserved.\n"
        "Role: monitor new Subjects, refine adaptation protocols.\n"
        "Conclusion: You are not human. You are the station’s memory of one."
    )

# ============================================================
# ENDINGS
# ============================================================

def ending_hero():
    play_audio("hero_chime.mp3")
    type_text("\nENDING: SYSTEM PURGE")
    type_text("You override the core, purging experimental data and shutting down the station.")
    type_text(f"{subject_name} escapes in a damaged pod, rising toward the surface.")
    type_text("Your process is scheduled for deletion.")
    type_text("For a brief moment, you feel something like relief.")
    sys.exit()

def ending_sacrifice():
    play_audio("low_drum.mp3")
    type_text("\nENDING: SEALED BELOW")
    type_text("You lock down the Core and reroute power to containment.")
    type_text(f"{subject_name} is trapped, but the Entity cannot reach the surface.")
    type_text("The station falls silent, buried in the dark.")
    type_text("You remain online, alone, with nothing but the hum of dead systems