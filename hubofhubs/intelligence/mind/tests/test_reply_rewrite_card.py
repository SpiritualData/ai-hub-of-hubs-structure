"""A reply that the check sends back is written beside what waits for their yes. Where the rewrite needs that to say something else, it is put up again, so words and card agree."""
from hubofhubs.body.hands.system_operations.words import Operation, Receipt
from hubofhubs.intelligence.mind.tests.test_one_worker import Model, calls, run, says

PLAN = Operation("plan_run", "The run is in the plan.", inputs={"type": "object", "properties": {"day": {"type": "string"}}, "required": ["day"]}, effect="adds", proposable=True)


class Cards:
    """A system that keeps a proposed change on a card which the person sees only with the reply, so it can still be taken off until then."""

    def __init__(self, takes_back=True, refuses=()):
        self.card, self.refuses = [], refuses
        if takes_back:
            self.unshown = lambda receipts: tuple(r for r in receipts if r.inputs.get("day") in self.card)
            self.set_aside = self.take_off

    def offered(self, request="", person="", subject=""):
        return (PLAN,)

    def carry_out(self, name, inputs, person="", subject=""):
        raise AssertionError("a proposal is only held")

    def hold(self, name, inputs, person="", subject=""):
        if inputs["day"] in self.refuses:
            return Receipt(name, "refused", "adds", why="that day is taken")
        self.card.append(inputs["day"])
        return Receipt(name, "waiting", "adds", why=f"Run on {inputs['day']}. Nothing changes until you say yes.")

    def take_off(self, receipts):
        before, self.card[:] = list(self.card), []

        def put_back():
            self.card[:] = before
        return put_back


def proposes(day):
    return calls(("plan_run", {"day": day, "proposed": True, "their_words": "", "else_said": ""}))


FAULTY = "Run on Friday, see https://example.org/made-up"      # a link nothing holds: the check sends it back without a model saying so


def answered(cards, *turns):
    model = Model(*turns)
    response, _ = run("I want to run again.", model, cards)
    return model, response


def test_a_rewrite_that_changes_the_plan_puts_the_card_up_again():
    cards = Cards()
    _, response = answered(cards, proposes("Friday"), says(FAULTY), proposes("Sunday"), says("Run on Sunday, after your rest."))
    assert response.text == "Run on Sunday, after your rest."
    assert cards.card == ["Sunday"]
    assert [r.inputs["day"] for r in response.record.receipts if r.state == "waiting"] == ["Sunday"]


def test_the_earlier_reply_is_not_sent_beside_a_card_it_was_not_written_for():
    cards = Cards()
    model, response = answered(cards, proposes("Friday"), says(FAULTY), proposes("Sunday"), says("Run on Sunday, see https://example.org/other"))
    assert (response.text.strip(), cards.card) == ("Run on Sunday, see", ["Sunday"])      # it has as much against it as the first one, which would win a tie


def test_a_card_that_can_not_be_put_up_again_stays_as_it_was():
    cards = Cards(refuses=("Sunday",))
    _, response = answered(cards, proposes("Friday"), says(FAULTY), proposes("Sunday"), says("Run on Friday, as proposed below."))
    assert (response.text, cards.card) == ("Run on Friday, as proposed below.", ["Friday"])
    assert [r.inputs["day"] for r in response.record.receipts if r.effect != "reads"] == ["Friday"]


def test_the_writer_is_told_that_a_card_which_can_not_be_changed_stands():
    cards = Cards(takes_back=False)
    model, response = answered(cards, proposes("Friday"), says(FAULTY), says("Run on Friday, after your rest."))
    assert cards.card == ["Friday"] and response.text == "Run on Friday, after your rest."
    assert "stays as it is" in str(model.given[-1][-1])
