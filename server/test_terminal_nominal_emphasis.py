import unittest
import polish as p

class TerminalNominalEmphasisTests(unittest.TestCase):
    def test_final_noun_restored(self):
        for term in ['fucking','damn','goddamn','bloody']:
            s='Who will do all the '+term+' development?';o='Who will do all the development?'
            with self.subTest(term=term):self.assertEqual(p.restore_terminal_nominal_emphasis(s,o),s)
    def test_pipeline_retains_filler_cleanup(self):
        s='Um, please keep going with the work as well. Who will do all the fucking development?'
        o='Please keep going with the work as well. Who will do all the development?'
        prefix='The team has finished the first part of the work and is ready to continue with the next part. '
        s,o=prefix+s,prefix+o
        result,diag=p.copyedit(s,lambda *_:o)
        self.assertEqual(result,o.replace('the development','the fucking development'))
        self.assertIn('terminal_nominal_emphasis',diag['local_repairs'])
    def test_controls(self):
        s='Who will do all the fucking development?';o='Who will do all the development?'
        cases=[(s,s),(o,o),(s,o.replace('Who','They')),(s,o.replace('development','testing')),
               (s,o[:-1]+'.'),('She said, "'+s+'"','She said, "'+o+'"'),
               ("'"+s+"'","'"+o+"'"),(s+' Sorry, leave that out.',o),
               ('I mean, '+s,o),('Forget that. '+s,o),('I saw them fucking around.','I saw them around.'),
               ('Who will do all the fucking','Who will do all the'),
               (s+' '+s,o+' '+o),(o+' '+s,o),
               ('Who will fix the damn Work?','Who will fix the Work?'),
               ('The fucking development.','The development.'),
               (s,'Who will do all the damn development?')]
        for source,output in cases:
            with self.subTest(source=source,output=output):self.assertEqual(p.restore_terminal_nominal_emphasis(source,output),output)
    def test_legitimate_cleanup_unchanged(self):
        s='Um, please finish the report.';o='Please finish the report.'
        self.assertEqual(p.copyedit(s,lambda *_:o)[0],o)

if __name__=='__main__':unittest.main()
