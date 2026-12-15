"""Example Matching: a person's request matched by meaning to labeled example requests, with a measure of how good the examples are.

Growing the examples from the mistakes (the loop). Too few examples is the usual reason the right label is not among the candidates, and the mistakes
say which wordings are missing. ``improve_examples(cases, labels, examples, make_matching, ask)`` runs: measure (``matching_report`` with
``leave_out=True``), ``grow_examples`` (one ``wordings_for_miss`` model call per miss: new wordings for the label the request should have landed on,
different in form from its existing examples and from the missed request), add them, build the matching again (this is where they are embedded), measure
again; it stops at the target share, after ``rounds``, or when a round adds nothing.

The rule that keeps the measure honest: a test request is never an example at run time. ``leave_out`` searches every request with the examples equal to it
left out (declared, learned from use or grown alike), ``grow_examples`` is handed every test request as ``protected`` and never adds one, and any wording
equal to an existing example of any label is dropped. Even so, a set grown on the test requests it is measured on is measured on its own mistakes, so keep
a held-out set the loop never sees and measure it only before the loop and after the last round: the gain there is the honest one. A miss that remains after
the loop is read, not papered over: two labels that serve the same request are reported as a pair to merge or to accept either, not fixed with examples.
"""
