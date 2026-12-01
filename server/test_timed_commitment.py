import json
import unittest
import meeting_quality as q

class TimedCommitmentTests(unittest.TestCase):
    def notes(self,text):
        response={k:[] for k in q.HEADINGS};response['summary']=['The report was discussed.']
        return q.selected_notes(q.passages(text),json.dumps(response))
    def test_relative_time_and_full_owner_quote(self):
        for sentence in ['Okay, after 30 minutes, we will send you the price.', 'In 2 hours, I will send the report.', 'Yes, in 1 minute, we will share the draft.']:
            self.assertIn('Alex: '+sentence,self.notes('**Alex:** '+sentence))
    def test_condition_stays_in_same_sentence(self):
        sentence='After 20 minutes, we will send the report if approval arrives.'
        self.assertIn('Alex: '+sentence,self.notes('**Alex:** '+sentence))
    def test_preceding_conditional_question_stays(self):
        text='**Blair:** If approval arrives, will you send the report?\n\n**Alex:** After 20 minutes, we will send the report.'
        self.assertIn('Blair: If approval arrives, will you send the report? Alex: After 20 minutes, we will send the report.',self.notes(text))
    def test_uncertain_and_missing_owners_abstain(self):
        for prefix in ['','**Uncertain speaker:** ']:
            self.assertNotIn('Action items',self.notes(prefix+'After 30 minutes, we will send the price.'))
    def test_questions_and_predictions_abstain(self):
        for sentence in ['After 30 minutes, we will send the price?', 'After 30 minutes, we will be late.', 'After 30 minutes, you will send the price.', 'After 30 minutes, Alex will send the price.']:
            self.assertNotIn('Action items',self.notes('**Alex:** '+sentence))
    def test_hypothetical_and_quoted_context_abstain(self):
        for text in ['Suppose we are agreeing. After 30 minutes, we will send the price.', 'For example. After 30 minutes, we will send the price.', 'He said, "After 30 minutes, we will send the price."', 'If we agreed. After 30 minutes, we will send the price.']:
            self.assertNotIn('Action items',self.notes('**Alex:** '+text))
    def test_uncertainty_and_incomplete_object_abstain(self):
        for sentence in ['After 30 minutes, we will probably send the price.', 'After 30 minutes, we will send you.', 'After 30 minutes, we will send the price, maybe.']:
            self.assertNotIn('Action items',self.notes('**Alex:** '+sentence))
    def test_later_revision_or_withdrawal_abstains(self):
        for after in ['Actually, tomorrow instead.', 'I withdraw that commitment.', 'We will send it next week.', 'That is no longer needed.']:
            self.assertNotIn('After 30 minutes',self.notes('**Alex:** After 30 minutes, we will send the price. '+after))
    def test_other_speaker_change_is_not_own_withdrawal(self):
        text='**Alex:** After 30 minutes, we will send the price.\n\n**Blair:** I will check my calendar.'
        self.assertIn('Alex: After 30 minutes, we will send the price.',self.notes(text))
    def test_existing_untimed_commitment_unchanged(self):
        sentence='We will send you the report tomorrow.'
        self.assertIn('Alex: '+sentence,self.notes('**Alex:** '+sentence))

if __name__=='__main__':unittest.main()
