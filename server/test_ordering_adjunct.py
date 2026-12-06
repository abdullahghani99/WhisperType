import unittest
import polish as p

class OrderingAdjunctTests(unittest.TestCase):
    source='How do we open the account first of all and then what is the next step?'
    output='How do we open the account?\n\nFirst of all, and then, what is the next step?'
    expected='How do we open the account first of all? And then, what is the next step?'
    def test_repairs_aligned_span_and_keeps_prefix(self):
        self.assertEqual(p.repair_first_of_all_attachment(self.source,self.output),self.expected)
        self.assertEqual(p.repair_first_of_all_attachment('We need access. '+self.source,'We need access. '+self.output),'We need access. '+self.expected)
    def test_article_cleanup_stays(self):
        self.assertEqual(p.repair_first_of_all_attachment(self.source.replace('the account','account'),self.output),self.expected)
    def test_idempotent(self):
        self.assertEqual(p.repair_first_of_all_attachment(self.source,self.expected),self.expected)
    def test_correction_quote_topic_and_different_words_abstain(self):
        pairs=[('She asked '+self.source,self.output),('"'+self.source+'"',self.output),(self.source+' Sorry, ask only the second question.',self.output),('How do we open the account? First of all, and then what is the next step?',self.output),(self.source,self.output.replace('open','close')),(self.source,self.output.replace('next step','final step')),(self.source+' '+self.source,self.output),(self.source.replace('?',' is unclear.'),self.output)]
        for s,o in pairs:
            with self.subTest(source=s,output=o):self.assertEqual(p.repair_first_of_all_attachment(s,o),o)
    def test_full_copyedit_preserves_questions(self):
        result,diag=p.copyedit(self.source,lambda *_:self.output)
        self.assertEqual(result,self.expected)
        self.assertIn('first_of_all_attachment',diag['local_repairs'])
if __name__=='__main__':unittest.main()
