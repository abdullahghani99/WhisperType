import unittest
from polish import restore_attempt_capability as repair, copyedit

class AttemptCapabilityTests(unittest.TestCase):
    def test_keeps_qualification_and_cleanup(self):
        source="Um, once the boxes arrive we'll also try if we can you know run the model."
        output='Once the boxes arrive, we will also try to run the model.'
        self.assertEqual(repair(source,output),'Once the boxes arrive, we will also try if we can run the model.')
    def test_contractions_and_first_person(self):
        self.assertEqual(repair("I'll try if I can finish it.","I will try to finish it."),'I will try if I can finish it.')
        self.assertEqual(repair("We will try if we can test it.","We'll try to test it."),"We'll try if we can test it.")
    def test_does_not_invent_capability(self):
        output="We'll try to run the model."
        self.assertEqual(repair('We will try to run the model.',output),output)
    def test_quotes_corrections_and_reporting_abstain(self):
        for prefix in ['He said ', 'Quote: ', '"', "'", '‘', 'Actually, ', 'Suppose ', 'Sorry, ']:
            self.assertEqual(repair(prefix+"we'll try if we can run the model.",'We will try to run the model.'),'We will try to run the model.')
    def test_later_correction_is_not_undone(self):
        s="We'll try if we can run the model. Actually, we will definitely run it."
        o='We will definitely run the model.'
        self.assertEqual(repair(s,o),o)
    def test_other_actor_and_additive_word_changes_abstain(self):
        source="We'll also try if we can run the model."
        for output in ['They will also try to run the model.','We will try to run the model.']:
            self.assertEqual(repair(source,output),output)
    def test_different_conditional_actor_abstains(self):
        self.assertEqual(repair("I'll try if we can run the model.",'I will try to run the model.'),'I will try to run the model.')
    def test_changed_predicate_or_boundary_abstains(self):
        source="We'll try if we can run the model."
        for output in ['We will try to run a different model.','We will try to run. The model is ready.']:
            self.assertEqual(repair(source,output),output)
    def test_different_condition_scope_abstains(self):
        source="We'll try if we can. Run the model."
        output='We will try to run the model.'
        self.assertEqual(repair(source,output),output)
    def test_duplicate_attempts_abstain(self):
        source="We'll try if we can run the model. We'll try if we can run the model."
        output='We will try to run the model.'
        self.assertEqual(repair(source,output),output)
    def test_already_qualified_is_idempotent(self):
        output="We'll try if we can run the model."
        self.assertEqual(repair(output,output),output)
    def test_full_copyedit_preserves_cleanup_without_extra_generation(self):
        source="Um, we'll also try if we can you know run the model."
        calls=[]
        def generate(system,text):calls.append(text);return 'We will also try to run the model.'
        output,diag=copyedit(source,generate)
        self.assertEqual(output,'We will also try if we can run the model.')
        self.assertEqual(len(calls),1)
        self.assertIn('attempt_capability',diag['local_repairs'])

if __name__=='__main__':unittest.main()
