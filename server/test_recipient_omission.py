import unittest
from polish import restore_omitted_transfer_recipient as repair,copyedit

class RecipientOmission(unittest.TestCase):
 def test_preserve_cleanup_and_recipient(self):
  s='Um, the agents are still sending you the reports for review, and, uh, we need to check them.'
  o='The agents are still sending the reports for review, and we need to check them.'
  expected='The agents are still sending you the reports for review, and we need to check them.'
  self.assertEqual(repair(s,o),expected)
  final,diag=copyedit(s,lambda *_:o);self.assertEqual(final,expected);self.assertIn('omitted_transfer_recipient',diag['local_repairs'])
 def test_same_quotation_owner(self):
  s='She said, "The agents are still sending you the reports for review." Can you check this?'
  o='She said, "The agents are still sending the reports for review."\n\nCan you check this?'
  self.assertEqual(repair(s,o),o.replace('sending the','sending you the'))
 def test_no_changed_quote_ownership(self):
  s='She said, "The agents are still sending you the reports for review." Can you check this?'
  for o in ['I said, "The agents are still sending the reports for review." Can you check this?', 'She said, The agents are still sending the reports for review. Can you check this?', 'She said, "The agents are still sending" the reports for review. Can you check this?']:
   with self.subTest(o=o):self.assertEqual(repair(s,o),o)
 def test_alternate_recipient_and_corrections(self):
  for s,o in [('I recently sent them the progress report to Jordan.','I recently sent the progress report to Jordan.'),('The agents are sending you, sorry, me the reports for review.','The agents are sending me the reports for review.'),('The agents are sending you the reports and me the invoices.','The agents are sending the reports and me the invoices.'),('The agents are sending you the reports, or rather, keeping them.','The agents are sending the reports, or rather, keeping them.')]:
   with self.subTest(s=s):self.assertEqual(repair(s,o),o)
 def test_no_changed_predicate_or_moved_recipient(self):
  s='The agents may send you the reports for review.'
  for o in ['The agents will send the reports for review.','The agents may send the reports to you for review.','The agents may send the invoices for review.']:
   with self.subTest(o=o):self.assertEqual(repair(s,o),o)
 def test_keep_uncertainty_and_negation(self):
  for s in ['The agents might send you the reports for review.','The agents will not send you the reports for review.']:
   self.assertEqual(repair(s,s.replace(' you ', ' ')),s)
 def test_no_existing_or_invented_recipient(self):
  s='The agents are sending you the reports for review.'
  self.assertEqual(repair(s,s),s)
  self.assertEqual(repair(s.replace(' you ', ' '),s.replace(' you ', ' ')),s.replace(' you ', ' '))
 def test_surviving_prepositional_recipient(self):
  for s,o in [('The agents are still sending you the reports, to you.','The agents are still sending the reports, to you.'),('The agents are still sending you the reports and sending them to you.','The agents are still sending the reports and sending them to you.')]:
   with self.subTest(s=s):self.assertEqual(repair(s,o),o)
 def test_literal_quoted_fillers(self):
  s='She said, "Um, the agents are sending you the reports for review."'
  o='She said, "The agents are sending the reports for review."'
  self.assertEqual(repair(s,o),o)
if __name__=='__main__':unittest.main()
