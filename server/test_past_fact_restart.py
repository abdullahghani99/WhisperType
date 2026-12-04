import unittest
import polish as p

class PastFactRestartTests(unittest.TestCase):
    source = "Keep the record. That's why we have to... That's where we started. We started this properly."
    merged = "Keep the record. That's why we have to start properly."
    repaired = "Keep the record. That's where we started. We started this properly."

    def test_repairs_completed_fact_and_keeps_other_cleanup(self):
        source = 'Um, ' + self.source
        # Helper retains cleaned prefix only if source/prefix words align; full
        # copyedit has clean_stutters handling normal filler independently.
        self.assertEqual(p.restore_past_fact_after_abandoned_obligation(self.source, self.merged), self.repaired)
        self.assertEqual(p.copyedit(self.source, lambda *_: self.merged)[0], self.repaired)

    def test_general_actor_verb_and_time(self):
        s="Keep the record. That's why they need to... That's when they tested. They tested the whole system."
        o="Keep the record. That's why they need to test the whole system."
        self.assertEqual(p.restore_past_fact_after_abandoned_obligation(s,o), "Keep the record. That's when they tested. They tested the whole system.")

    def test_safe_controls_abstain(self):
        pairs=[
            (self.source,self.repaired),
            (self.source.replace('have to...', 'have to.'),self.merged),
            (self.source.replace('We started this', 'They started this'),self.merged),
            (self.source,self.merged.replace('start properly','start quickly')),
            (self.source,self.merged.replace('Keep the record','Delete the record')),
            ('She said, "'+self.source+'"',self.merged),
            (self.source+' Sorry, that was wrong.',self.merged),
            (self.source.replace('where we started','where we had started'),self.merged),
            (self.source.replace('this properly','this properly if approved'),self.merged),
            (self.source.replace('started','stopped'),self.merged.replace('start','stop')),
            ("We need to... We need to start properly.", "We need to start properly."),
            ("We started properly, no, we need to start properly.","We need to start properly."),
            ("We have to start properly. We started properly.","We have to start properly."),
        ]
        for s,o in pairs:
            with self.subTest(source=s,output=o):self.assertEqual(p.restore_past_fact_after_abandoned_obligation(s,o),o)

    def test_guard_does_not_accept_unrelated_loss(self):
        bad=self.merged.replace('Keep the record. ', '')
        self.assertEqual(p.restore_past_fact_after_abandoned_obligation(self.source,bad),bad)

if __name__=='__main__':unittest.main()
