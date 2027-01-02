import unittest
from polish import restore_completed_action_recap as repair, copyedit

class CompletedActionRecap(unittest.TestCase):
    source = 'The manager asked me to draft the letter and call the client, which I did draft the letter and submitted it to her.'
    compressed = 'The manager asked me to draft the letter and call the client, which I did.'
    expected = 'The manager asked me to draft the letter and call the client. I did draft the letter, and I submitted it to her.'
    def test_pipeline_does_not_weaken_short_source_fallback(self):
        output,diag=copyedit(self.source,lambda *args:self.compressed)
        self.assertEqual(output,self.source)
        self.assertEqual(diag['status'],'verbatim_recovery')
    def test_moved_completion_is_not_duplicated(self):
        output=self.compressed+' I drafted the letter and submitted it to her.'
        self.assertEqual(repair(self.source,output),output)
    def test_rephrased_moved_completion_is_not_duplicated(self):
        source=self.source+' Why is the project blocked?'
        output=self.compressed+' I drafted the letter and sent it to her. Why is the project blocked?'
        self.assertEqual(repair(source,output),output)
    def test_changed_trailing_boundary_abstains(self):
        source=self.source+' Why is the project blocked?'
        output=self.compressed+' She received the document. Why is the project blocked?'
        self.assertEqual(repair(source,output),output)
    def test_preserves_requested_but_unconfirmed_action(self):
        self.assertEqual(repair(self.source,self.compressed),self.expected)
        self.assertNotIn('I called',self.expected)
    def test_keeps_duplicate_recap_cleanup(self):
        source='The manager asked me to draft the letter, which I did draft the letter.'
        output='The manager asked me to draft the letter, which I did.'
        self.assertEqual(repair(source,output),output)
    def test_complete_rewrite_is_unchanged(self):
        output='The manager asked me to draft the letter and call the client. I drafted the letter and submitted it to her.'
        self.assertEqual(repair(self.source,output),output)
    def test_negated_uncertain_retracted_changed_actor_untouched(self):
        for phrase in ['did not submit it to her','didn’t submit it to her','I think submitted it to her','maybe submitted it to her','she submitted it to her','will submit it to her']:
            with self.subTest(phrase=phrase):
                source=self.source.replace('submitted it to her',phrase)
                self.assertEqual(repair(source,self.compressed),self.compressed)
        for tail in [' Sorry, I did not submit it.',' Actually, that was wrong.']:
            self.assertEqual(repair(self.source+tail,self.compressed),self.compressed)
    def test_duplicate_anchors_untouched(self):
        for source,output in [(self.source+' '+self.source,self.compressed),(self.source,self.compressed+' '+self.compressed)]:
            self.assertEqual(repair(source,output),output)
    def test_quoted_reported_conditional_untouched(self):
        for before in ['He said ', 'She explained that ', 'The note reads that ', 'If ', 'Maybe ', '"']:
            source=before+self.source;output=before+self.compressed
            self.assertEqual(repair(source,output),output)
    def test_changed_head_abstains(self):
        output=self.compressed.replace('manager','reviewer')
        self.assertEqual(repair(self.source,output),output)
    def test_same_verb_different_object_abstains(self):
        source='The manager asked me to submit the letter, which I did submit the letter and submitted the attachment.'
        output='The manager asked me to submit the letter, which I did.'
        self.assertEqual(repair(source,output),output)
    def test_unanchored_first_action_abstains(self):
        source=self.source.replace('which I did draft the letter','which I did prepare the letter')
        self.assertEqual(repair(source,self.compressed),self.compressed)
    def test_optional_article_cleanup_and_surrounding_questions(self):
        source=self.source.replace('The manager','Manager')+' Did she receive it?'
        output=self.compressed+' Did she receive it?'
        self.assertEqual(repair(source,output),self.expected+' Did she receive it?')
    def test_source_recipient_not_inferred(self):
        source=self.source.replace('submitted it to her','sent it to the reviewer')
        expected=self.expected.replace('submitted it to her','sent it to the reviewer')
        self.assertEqual(repair(source,self.compressed),expected)

if __name__=='__main__':unittest.main()
