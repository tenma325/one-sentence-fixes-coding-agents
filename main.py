"""A system-prompt sentence that closes the verification loop coding agents skip.

This program carries the entry for the make.fun bounty 'One Sentence
That Fixes Coding Agents' (Duncan Makoyo). The submission is a single
sentence, under 200 characters, written to be pasted unchanged into a
system prompt or a CLAUDE.md file for an AI coding agent.

The failure mode it targets is the broken verification loop: an agent
edits code, feels confident, and declares the work done without ever
running the one check that would have caught the regression it just
introduced. Hallucinated APIs and silent breakage both survive
because nothing in the prompt forces the agent to look for proof
that it is wrong before it reports success.

The sentence therefore does not offer advice. It names three concrete
acts, in order — read the actual error, run the test, cite the file
changed — and it makes 'done' conditional on doing them. That is the
loop a working engineer recognises: evidence first, claim second.
"""

from pathlib import Path

ENTRY = (
    "Never declare done without running the smallest check that could "
    "prove you wrong: read the actual error, run the test, and cite "
    "the file you changed."
)

# The three evidence acts the sentence demands, in the order a
# careful engineer performs them. Reading comes before running,
# because a test result means little until you know which error
# you were actually chasing, and citation comes last, because it
# is the receipt that ties the claim back to a concrete change.
EVIDENCE_ACTS = ("read the actual error", "run the test", "cite the file you changed")


def evidence_acts_in_order(line: str) -> bool:
    """Check that the sentence's three evidence acts stay in order.

    The persuasion is procedural: each act produces the input for
    the next one. If the order scrambled, the sentence would read
    like a checklist of good intentions instead of a loop that an
    agent can actually execute step by step without deciding what
    to do next.
    """
    cursor = 0
    for act in EVIDENCE_ACTS:
        found = line.find(act, cursor)
        if found < 0:
            return False
        cursor = found + len(act)
    return True


def starts_with_a_prohibition(line: str) -> bool:
    """A fix-it sentence should open by forbidding the failure.

    Advice that begins with a suggestion can be postponed, and a
    coding agent under time pressure will postpone it. Opening
    with 'Never declare done' turns the line into a gate on the
    exact moment the failure happens: the success report itself.
    """
    return line.startswith("Never declare done")


def smallest_check_is_named(line: str) -> bool:
    """Check that the sentence names a check sized to the claim.

    'Run the tests' alone invites the agent to run everything and
    learn nothing, or to run nothing and call it close enough.
    Naming the smallest check that could prove you wrong makes the
    verification proportional: one focused test, one real error,
    one cited file — small enough to always happen, strong enough
    to catch the regression that confidence would have shipped.
    """
    return "smallest check that could prove you wrong" in line


def fits_in_a_system_prompt(line: str) -> bool:
    """One sentence, no newline, within the bounty's 200 character cap.

    A system prompt line earns its place only if it is short
    enough to remember, paste and repeat verbatim, so this helper
    enforces the physical limits that keep the sentence portable
    between a prompt file, a CLAUDE.md and a code review comment.
    """
    return "\n" not in line and 1 <= len(line) <= 200 and line.endswith(".")


def main() -> None:
    assert fits_in_a_system_prompt(ENTRY), "entry must be one sentence within the cap"
    assert starts_with_a_prohibition(ENTRY), "entry must open with the prohibition"
    assert evidence_acts_in_order(ENTRY), "evidence acts must stay in order"
    assert smallest_check_is_named(ENTRY), "entry must name the smallest falsifying check"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
