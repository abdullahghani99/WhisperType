import json,unittest
import meeting_quality as m

class DiscoursePromiseTests(unittest.TestCase):
    def render(self,source):
        return m.selected_notes(m.passages(source),json.dumps(dict(summary=['The draft was discussed.'],decisions=[],action_items=[],open_questions=[])))
    def test_full_sentence_and_owner_retained(self):
        out=self.render('**Speaker 1:** So I will send to both of you the list of questions for review.')
        self.assertIn('**Action items:**\n- Speaker 1: So I will send to both of you the list of questions for review.',out)
    def test_conditional_tail_retained(self):
        out=self.render('**Speaker 1:** Then, I will share the draft with you if the manager approves it.')
        self.assertIn('Then, I will share the draft with you if the manager approves it.',out)
    def test_question_condition_from_other_speaker_retained(self):
        out=self.render('**Speaker 2:** If we receive approval, can you send the draft?\n\n**Speaker 1:** So I will send the draft tomorrow.')
        self.assertIn('Speaker 2: If we receive approval, can you send the draft? Speaker 1: So I will send the draft tomorrow.',out)
    def test_invalid_controls(self):
        for s in [
            '**Speaker 1:** So I will send the draft tomorrow?',
            '**Speaker 1:** So I will send to both of you.',
            '**Speaker 1:** So I will send the.',
            '**Speaker 1:** So I will send the draft to.',
            '**Speaker 1:** So I will be late tomorrow.',
            '**Uncertain speaker:** So I will send the draft tomorrow.',
            '**Speaker 1:** So I will send the draft tomorrow. I withdraw that commitment.',
            '**Speaker 1:** So I will send the draft tomorrow. Actually, I will not send it.',
            '**Speaker 1:** She said this. So I will send the draft tomorrow.',
            '**Speaker 1:** "So I will send the draft tomorrow."',
            "**Speaker 1:** 'So I will send the draft tomorrow.'",
            '**Speaker 2:** Imagine an example dialogue.\n\n**Speaker 1:** So I will send the draft tomorrow.',
            '**Speaker 2:** Only if we get approval.\n\n**Speaker 1:** So I will send the draft tomorrow.',
            '**Speaker 1:** So I will send the draft tomorrow.\n\n**Speaker 2:** So I will send the draft tomorrow.',
        ]:
            with self.subTest(source=s):self.assertNotIn('**Action items:**',self.render(s))
    def test_ordinary_commitment_preserved(self):
        self.assertIn('Speaker 1: I will send the draft tomorrow.',self.render('**Speaker 1:** I will send the draft tomorrow.'))
    def test_summary_preserved(self):
        self.assertTrue(self.render('**Speaker 1:** So I will send the draft tomorrow.').startswith('**Summary:**\n- The draft was discussed.'))
    def test_shorter_model_excerpt_not_duplicated(self):
        s=m.passages('**Speaker 1:** So I will send the draft tomorrow.')
        raw=json.dumps(dict(summary=['The draft was discussed.'],decisions=[],action_items=['I will send the draft tomorrow.'],open_questions=[]))
        out=m.selected_notes(s,raw);self.assertEqual(out.count('send the draft tomorrow.'),1);self.assertIn('So I will',out)

if __name__=='__main__':unittest.main()
