import unittest
from meeting_quality import passages, ground_opposition_rationale as repair, selected_notes
import json

class OppositionRationaleTests(unittest.TestCase):
    source="**Blair:** From Alex's point of view, we should use a separate checkout, which I disagree with. And the reason being is I am trying to prevent splitting traffic.\n\n**Alex:** I propose using a separate checkout."
    summary='Alex initially proposed using a separate checkout to prevent traffic split, while Blair preferred the main checkout.'

    def test_attribution_repaired_with_exact_reason_and_unrelated_text(self):
        output=repair(passages(self.source),self.summary)
        self.assertIn('Alex initially proposed using a separate checkout, while Blair preferred the main checkout.',output)
        self.assertIn('Blair said: “From Alex\'s point of view',output)
        self.assertIn('which I disagree with. And the reason being is I am trying to prevent splitting traffic.',output)
        self.assertNotIn('checkout to prevent',output)
        self.assertEqual(repair(passages(self.source),output),output)

    def test_comparison_with_instead_is_not_a_retraction(self):
        source=self.source+"\n\n**Blair:** Why use a separate checkout instead of the main checkout?"
        self.assertIn('Blair said:',repair(passages(source),self.summary))

    def test_already_faithful_summary_is_unchanged(self):
        s='Alex proposed a separate checkout. Blair opposed it to prevent splitting traffic.'
        self.assertEqual(repair(passages(self.source),s),s)

    def test_proposer_can_share_reason(self):
        s=self.source+' I also want to prevent splitting traffic.'
        self.assertEqual(repair(passages(s),self.summary),self.summary)

    def test_withdrawn_objection_abstains(self):
        for tail in ['I withdraw my objection.','I now support the separate checkout.','Correction, I agree with the proposal.']:
            s=self.source+'\n\n**Blair:** '+tail
            self.assertEqual(repair(passages(s),self.summary),self.summary)

    def test_quoted_hypothetical_negated_and_unknown_speaker_abstain(self):
        for s in [self.source.replace('From Alex', 'Suppose from Alex'),self.source.replace('From Alex', '"From Alex'),self.source.replace('I am trying','I am not trying'),self.source.replace('Blair','Uncertain speaker')]:
            self.assertEqual(repair(passages(s),self.summary),self.summary)

    def test_nonadjacent_or_other_speaker_reason_abstains(self):
        for replacement in ['On another topic, the reason being is', '**Casey:** And the reason being is', 'Let us discuss the budget. And the reason being is']:
            s=self.source.replace('And the reason being is',replacement)
            self.assertEqual(repair(passages(s),self.summary),self.summary)

    def test_changed_topic_and_different_reason_abstain(self):
        for s in [self.summary.replace('separate checkout','second warehouse'), self.summary.replace('traffic split','payment failures'), 'Blair said that '+self.summary]:
            self.assertEqual(repair(passages(self.source),s),s)

    def test_ambiguous_multiple_objections_abstain(self):
        s=self.source+'\n\n**Casey:** From Alex\'s point of view, we should use a separate checkout, which I disagree with. And the reason being is I am trying to prevent splitting traffic.'
        self.assertEqual(repair(passages(s),self.summary),self.summary)

    def test_size_limit_keeps_summary(self):
        s=self.summary+' '+'More discussion. '*100
        self.assertEqual(repair(passages(self.source),s),s)

    def test_complete_renderer_preserves_accepted_task(self):
        source=self.source+'\n\n**Alex:** I will send the revised checklist tomorrow.'
        raw=json.dumps({'summary':[self.summary],'decisions':[],'action_items':[],'open_questions':[]})
        result=selected_notes(passages(source),raw)
        self.assertIn('Blair said:',result)
        self.assertIn('Alex: I will send the revised checklist tomorrow.',result)

if __name__=='__main__':unittest.main()
