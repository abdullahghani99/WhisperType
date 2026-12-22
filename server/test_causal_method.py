import unittest
from polish import repair_causal_method_question as repair,copyedit
class CausalMethodQuestion(unittest.TestCase):
 def test_question_with_long_causal_context(self):
  s='What is the best way to manage this properly because this was happening before as well and now this is happening here as well although I have increased the memory and storage.'
  self.assertEqual(repair(s,s),s[:-1]+'?')
  out,diag=copyedit(s,lambda *_:s);self.assertEqual(out,s[:-1]+'?');self.assertIn('causal_method_question',diag['local_repairs'])
 def test_aligned_punctuation_and_cleanup(self):
  s='What is the safest method to handle this because we have seen this failure before.'
  o='What is the safest method to handle this, because we have seen this failure before.'
  self.assertEqual(repair(s,o),o[:-1]+'?')
 def test_nominal_subjects(self):
  for s in ['What is the best way to handle this is still unclear because we have limited information.','What is the right approach to handle this depends on the team because they have the information.']:
   with self.subTest(s=s):self.assertEqual(repair(s,s),s)
 def test_quote_and_reporting(self):
  for s in ['She asked what is the best way to handle this because we have seen this before.','"What is the best way to handle this because we have seen this before."','What is the best way to handle this because we have seen "that" before.']:
   with self.subTest(s=s):self.assertEqual(repair(s,s),s)
 def test_multiple_boundaries_and_questions(self):
  for s in ['What is the best way to handle this because we have seen this before. Make sure the logs stay intact.','What is the best way to handle this because we have seen this before and can you explain the cause.','What is the best way to handle this because we have seen this before; keep the logs.']:
   with self.subTest(s=s):self.assertEqual(repair(s,s),s)
 def test_changed_content_and_uncertainty(self):
  s='What is the best way to handle this because we have not seen this before.'
  o=s.replace('not ','');self.assertEqual(repair(s,o),o)
  self.assertEqual(repair(s,s),s[:-1]+'?')
 def test_independent_plan_tail(self):
  s='What is the best way to handle this because we have seen this before and I will send the report tomorrow.'
  self.assertEqual(repair(s,s),s)
 def test_existing_mark_and_incomplete_tail(self):
  for s in ['What is the best way to handle this because we have seen this before?','What is the best way to handle this because we have seen this before!','What is the best way to handle this because we have seen this before and.']:
   with self.subTest(s=s):self.assertEqual(repair(s,s),s)
if __name__=='__main__':unittest.main()
