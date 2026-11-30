import unittest
import polish

class ExclamatoryRunTests(unittest.TestCase):
    def test_preserves_emphatic_counts_and_other_cleanup(self):
        for word in ['Go','Stop','Wait','Help','Yes','No']:
            for n in [3,5,8]:
                src='Um, we are ready. '+', '.join([word]*n)+'!'
                out='We are ready. '+', '.join([word]*2)+'!'
                result=polish.restore_exclamatory_run(src,out)
                self.assertEqual(result,'We are ready. '+', '.join([word]*n)+'!')
                self.assertEqual(polish.restore_exclamatory_run(src,result),result)
    def test_whole_utterance_and_following_sentence(self):
        self.assertEqual(polish.restore_exclamatory_run('Go, go, go, go! Check the gate.','Go, go! Check the gate.'),'Go, go, go, go! Check the gate.')
    def test_ordinary_restart_cleanup_is_unchanged(self):
        for src,out in [('The the the report is ready!','The report is ready!'),('Go go go to the gate!','Go to the gate!'),('I, I, I need help!','I need help!'),('Go, go, go to the gate!','Go to the gate!'),('Go, go, go.','Go, go.'),('The, the, the!','The, the!'),('We, we, we!','We, we!')]:
            self.assertEqual(polish.restore_exclamatory_run(src,out),out)
    def test_paraphrase_single_word_and_changed_punctuation_abstain(self):
        for out in ['Go!','Hurry!','Go, go?','Go, go.','Go and go!']:
            self.assertEqual(polish.restore_exclamatory_run('Go, go, go!',out),out)
    def test_quotes_corrections_and_reports_abstain(self):
        for src,out in [('He said "Go, go, go!"','He said "Go, go!"'),("He said 'Go, go, go!'","He said 'Go, go!'"),('Go, go, go! Sorry, stop.','Go, go! Sorry, stop.'),('Example: Go, go, go!','Example: Go, go!'),('Go, go, go! I mean stop.','Go, go! I mean stop.')]:
            self.assertEqual(polish.restore_exclamatory_run(src,out),out)
    def test_changed_context_or_duplicate_runs_abstain(self):
        for src,out in [('Keep going. Go, go, go!','Stop moving. Go, go!'),('Go, go, go! Check the gate.','Go, go! Open the door.'),('Go, go, go! Go, go, go!','Go, go! Go, go!')]:
            self.assertEqual(polish.restore_exclamatory_run(src,out),out)
    def test_no_new_repetition_and_bounded_source(self):
        for src,out in [('Go, go!','Go, go!'),('Go, go, go!','Go, go, go!'),(', '.join(['Go']*9)+'!','Go, go!')]:
            self.assertEqual(polish.restore_exclamatory_run(src,out),out)
    def test_complete_pipeline_keeps_meaning_and_cleanup(self):
        src="Um, we are ready. Go, go, go, go, go!"
        out="We are ready. Go, go, go!"
        result,diag=polish.copyedit(src,lambda *_:out)
        self.assertEqual(result,"We are ready. Go, go, go, go, go!")
        self.assertIn('exclamatory_run',str(diag))

if __name__=='__main__':unittest.main()
