import unittest

if __package__:
    from .example import answer, retrieve, Entry, CATALOGUE
else:
    from example import answer, retrieve, Entry, CATALOGUE


class RetrievalTest(unittest.TestCase):
    def test_same_query_different_evidence(self):
        self.assertIn("[N-01]", answer("north", "parcel collection"))
        self.assertIn("[S-01]", answer("south", "parcel collection"))

    def test_empty_or_unknown(self):
        for name, query in [("north", ""), ("", "parcel collection"),
                            ("unknown", "parcel collection"), ("north", "the parcel")]:
            self.assertIsNone(retrieve(name, query))

    def test_abstain_on_tie(self):
        other = Entry("north", "N-03", "Parcel collection opens at dawn.")
        self.assertIsNone(retrieve("north", "parcel collection", CATALOGUE + (other,)))

    def test_no_partial_answer(self):
        self.assertIsNone(retrieve("north", "parcel collection fees"))
