import unittest
import polish as p
class CompoundHead(unittest.TestCase):
 def check(self,s,o,w=None):self.assertEqual(p.restore_closed_qualifiers(s,o),o if w is None else w)
 def test_fraud(self):self.check('It is not a fraud hold obviously someone checked.','It is not a fraud; obviously someone checked.','It is not a fraud hold; obviously someone checked.')
 def test_credit(self):self.check('Please remove the credit hold before sending.','Please remove the credit before sending.','Please remove the credit hold before sending.')
 def test_security(self):self.check('Please complete the security review before release.','Please complete the security before release.','Please complete the security review before release.')
 def test_payment(self):self.check('Please complete the payment check before sending.','Please complete the payment before sending.','Please complete the payment check before sending.')
 def test_cleanup(self):self.check('Um, um, it is not a fraud hold obviously someone checked.','It is not a fraud; obviously someone checked.','It is not a fraud hold; obviously someone checked.')
 def test_kept(self):self.check('Please remove the credit hold before sending.','Please remove the credit hold before sending.')
 def test_plain(self):self.check('It is not a fraud obviously someone checked.','It is not a fraud; obviously someone checked.')
 def test_command(self):self.check('It is not a fraud. Hold the payment now.','It is not a fraud. Hold the payment now.')
 def test_quote(self):self.check('She said "it is not a fraud hold".','She said "it is not a fraud".')
 def test_correction(self):self.check('It is not a fraud hold, sorry, a fraud claim.','It is not a fraud claim.')
 def test_replacement(self):self.check('Please remove the credit hold before sending.','Please remove the credit review before sending.')
 def test_ambiguous(self):self.check('Please remove the credit hold before sending. Please remove the credit before checking.','Please remove the credit before sending. Please remove the credit before checking.')
 def test_no_determiner(self):self.check('Fraud hold obviously someone checked.','Fraud obviously someone checked.')
 def test_changed_context(self):self.check('Please remove the credit hold before sending.','Please resolve the credit before sending.')
if __name__=='__main__':unittest.main()
