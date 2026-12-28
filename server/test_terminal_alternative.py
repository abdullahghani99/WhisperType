import unittest
import polish as p
class TerminalAlternative(unittest.TestCase):
 def test_article_cleanup_preserved(self):
  self.assertEqual(p.restore_closed_qualifiers('When you say Locker, do you mean Archive tribe or what?','When you say Locker, do you mean the Archive tribe?'),'When you say Locker, do you mean the Archive tribe or what?')
 def test_statement_uncertainty(self):
  self.assertEqual(p.restore_closed_qualifiers('Maybe there is no direct connection or what.','Maybe there is no direct connection.'),'Maybe there is no direct connection or what.')
 def test_surrounding_cleanup(self):
  self.assertEqual(p.restore_closed_qualifiers('Um, um, is the server down or what?','Is the server down?'),'Is the server down or what?')
 def test_already_kept(self):
  s='Is the server down or what?';self.assertEqual(p.restore_closed_qualifiers(s,s),s)
 def test_embedded_clause(self):
  s='Do you mean the archive or what we discussed?';o='Do you mean the archive?';self.assertEqual(p.restore_closed_qualifiers(s,o),o)
 def test_quoted_ownership(self):
  s='She said, "Is the server down or what?"';o='She said, "Is the server down?"';self.assertEqual(p.restore_closed_qualifiers(s,o),o)
 def test_correction(self):
  s='Correction, is the server down or what?';o='Is the server down?';self.assertEqual(p.restore_closed_qualifiers(s,o),o)
 def test_duplicate_anchor(self):
  s='The server down message says server down or what?';o='The server down message says server down?';self.assertEqual(p.restore_closed_qualifiers(s,o),o)
 def test_repeat_cleanup(self):
  s='Is the server down or what or what?';o='Is the server down or what?';self.assertEqual(p.restore_closed_qualifiers(s,o),o)
 def test_new_alternative(self):
  s='Is the server down or what?';o='Is the server down or restarting?';self.assertEqual(p.restore_closed_qualifiers(s,o),o)
 def test_changed_anchor(self):
  s='Is the server down or what?';o='Is the server offline?';self.assertEqual(p.restore_closed_qualifiers(s,o),o)
 def test_unfinished_tail(self):
  s='Is the server down or what';o='Is the server down?';self.assertEqual(p.restore_closed_qualifiers(s,o),o)
if __name__=='__main__':unittest.main()
