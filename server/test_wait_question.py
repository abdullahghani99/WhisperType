import unittest
import polish

class WaitQuestionTests(unittest.TestCase):
    def check(self, source, output, expected=None):
        self.assertEqual(polish.repair_wait_prefixed_question(source, output), output if expected is None else expected)
    def test_inversion(self):
        self.check('wait can we finish the report today','Wait, can we finish the report today.','Wait, can we finish the report today?')
    def test_causal_scope(self):
        self.check('Wait can we review all the open items and see what is stale because every message repeats the incomplete list','Wait, can we review all the open items and see what is stale because every message repeats the incomplete list.','Wait, can we review all the open items and see what is stale because every message repeats the incomplete list?')
    def test_negation(self):
        self.check('Wait can we not remove the records because they are needed','Wait, can we not remove the records because they are needed.','Wait, can we not remove the records because they are needed?')
    def test_uncertainty(self):
        self.check('Wait could we maybe review the plan','Wait, could we maybe review the plan.','Wait, could we maybe review the plan?')
    def test_nominal(self):self.check('Wait can we deploy is the question','Wait, can we deploy is the question.')
    def test_nominal_reporting(self):self.check('Wait can we proceed is what she asked','Wait, can we proceed is what she asked.')
    def test_quoted(self):self.check('She said "wait can we proceed"','She said "wait can we proceed".')
    def test_heading(self):self.check('Wait can we proceed is the title','Wait, can we proceed is the title.')
    def test_statement_tail(self):self.check('Wait can we finish this and I will send the report','Wait, can we finish this and I will send the report.')
    def test_correction(self):self.check('Wait can we use blue sorry green','Wait, can we use green.')
    def test_imperative(self):self.check('Wait for the report and send it','Wait for the report and send it.')
    def test_unfinished(self):self.check('Wait can we finish because','Wait, can we finish because.')
    def test_multiple_sentences(self):self.check('Wait can we finish. I will send it.','Wait, can we finish. I will send it.')
    def test_existing_question(self):self.check('Wait can we finish?','Wait, can we finish?')
    def test_changed_words(self):self.check('Wait can we really really finish','Wait, can we really finish.')
    def test_no_false_acceptance(self):
        source='Wait can we remove the red records because they are old.'
        result,_=polish.copyedit(source,lambda _s,_t:'Wait, can we remove the blue records because they are old.')
        self.assertIn('red records',result);self.assertNotIn('blue',result)
    def test_legitimate_cleanup(self):
        source='Wait can can we finish the report today.'
        output,_=polish.copyedit(source,lambda _s,_t:'Wait, can we finish the report today?')
        self.assertEqual(output,'Wait, can we finish the report today?')
    def test_resumed_predicates(self):
        for tail in ['has already been answered','would be ideal','seems easy','needs to be resolved','is useful']:
            source='Wait can we proceed '+tail+'.'
            with self.subTest(tail=tail):self.check(source,source)
    def test_real_apology(self):
        source='Wait can we apologize because I am sorry for the mistake.'
        self.check(source,source)
        result,_=polish.copyedit(source,lambda _s,_t:source[:-1]+'?')
        self.assertIn('I am sorry',result)

if __name__=='__main__':unittest.main()
