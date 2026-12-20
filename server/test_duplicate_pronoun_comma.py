import unittest
import polish as m
class DuplicatePronounCommaTests(unittest.TestCase):
 def test_object_subject_duplicate(self):
  source='Every time I ask you, you say it is ready.'
  self.assertEqual(m.project_punctuation(source,'Every time I ask, you say it is ready.'),source)
 def test_it_object_subject_duplicate(self):
  source='I checked it, it was still broken.'
  self.assertEqual(m.project_punctuation(source,'I checked, it was still broken.'),source)
 def test_preserve_other_cleanup(self):
  source="Dude, I've been asking you for a long time and every time I ask you, you say you haven't done. What the fuck is that?"
  proposed="Dude, I've been asking you for a long time, and every time I ask, you say you haven't done. What the fuck is that?"
  self.assertEqual(m.project_punctuation(source,proposed),source.replace('time and','time, and'))
 def test_preserve_existing_comma(self):
  source='When I ask, you, you answer.'
  self.assertEqual(m.project_punctuation(source,'When I ask, you answer.'),source)
 def test_legitimate_vocative(self):
  self.assertEqual(m.project_punctuation('When I ask you answer.','When I ask, you answer.'),'When I ask, you answer.')
 def test_retained_both_pronouns(self):
  source='I ask you, you answer.'
  self.assertEqual(m.project_punctuation(source,source),source)
 def test_emphasis_and_question(self):
  source='You, you are the one who said it. Can you fix it?'
  self.assertEqual(m.project_punctuation(source,'You are the one who said it. Can you fix it?'),source)
if __name__=='__main__':unittest.main()
