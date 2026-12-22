"""How an AI is asked to say how sure it is, in the same call that gives the answer: one wording for every prompt, because the measured table (``calibration.csv``) holds for this wording only."""
SURE_LEVELS = (0.0, 0.25, 0.5, 0.75, 1.0)
SURE_RULE = ("the chance that this person, shown your answer, would keep it as it is: 1 only when their own words settle it, 0.75 when their words lean clearly this way, 0.5 when another answer "
             "is about as likely, 0.25 when it is one guess among several, 0 when nothing they said bears on it")
