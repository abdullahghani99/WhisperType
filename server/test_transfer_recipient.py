import unittest
import polish as p

class TransferRecipientTests(unittest.TestCase):
    clause='the agents are still sending you the reports for review'
    def test_complete_clause_restores_recipient(self):
        source='Whenever I am on the desk, '+self.clause+', which I am not sure.'
        output='Whenever I am at the desk, '+self.clause.replace('you','me')+', which I am not sure about.'
        self.assertEqual(p.restore_aligned_transfer_recipient(source,output),output.replace('sending me','sending you'))
    def test_pipeline_keeps_grammar_cleanup(self):
        source='And also I see that whenever I am on the desk, the agents are still sending you the reports for anything they want to get done, which I am not really sure.'
        output='And also, I see that whenever I am at the desk, the agents are still sending me the reports for anything they want to get done, which I am not really sure about.'
        result,diag=p.copyedit(source,lambda *_:output)
        self.assertEqual(result,output.replace('sending me','sending you'))
        self.assertIn('transfer_recipient',diag['local_repairs'])
    def test_controls_abstain(self):
        s=self.clause+'.';wrong=s.replace('you','me')
        cases=[(s,s),(wrong,wrong),(s,wrong.replace('agents','managers')),
          (s,wrong.replace('sending','withholding')),(s,wrong.replace('reports','invoices')),
          ('She said, "'+s+'"','She said, "'+wrong+'"'),
          (s+' Sorry, I meant me.',wrong),
          (s+' '+s,wrong+' '+wrong),
          ('The agents are sending you the reports and me the invoices.','The agents are sending me the reports and you the invoices.'),
          ('The agents are sending you the reports if approved.','The agents are sending me the reports.'),
          ('Please send you the reports.','Please send me the reports.'),
          ('The agents are sending you.','The agents are sending me.'),
          ("'"+s+"'","'"+wrong+"'")]
        for source,output in cases:
            with self.subTest(source=source,output=output):self.assertEqual(p.restore_aligned_transfer_recipient(source,output),output)
    def test_meaningful_filler_cleanup_stays(self):
        source='Um, the agents are still sending you the reports for review.'
        output='The agents are still sending you the reports for review.'
        self.assertEqual(p.copyedit(source,lambda *_:output)[0],output)

if __name__=='__main__':unittest.main()
