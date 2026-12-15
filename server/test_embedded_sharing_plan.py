import json
import unittest
import meeting_quality as m

class EmbeddedPlanTests(unittest.TestCase):
    lead = 'The samples are ready '
    tail = "so i'm going to share this one to you and then we will see if it works in the portal"
    def source(self, text, speaker='Speaker 1'):
        return m.passages('**'+speaker+':** '+text)
    def test_exact_tail_keeps_uncertain_followthrough(self):
        s=self.source(self.lead+self.tail)
        self.assertEqual(m.embedded_sharing_plan_excerpts(s,''), ['Speaker 1: '+self.tail])
    def test_condition_is_not_trimmed(self):
        tail='so I am going to send the draft to you if the manager approves it.'
        self.assertEqual(m.embedded_sharing_plan_excerpts(self.source('The draft is ready '+tail),''), ['Speaker 1: '+tail])
    def test_plan_rendering_preserves_summary_and_is_not_accepted_task(self):
        response=json.dumps(dict(summary=['The samples are ready.'], decisions=[],action_items=[],open_questions=[]))
        out=m.selected_notes(self.source(self.lead+self.tail),response)
        self.assertIn('**Summary:**\n- The samples are ready.',out)
        self.assertIn('**Plan excerpts:**\n- Speaker 1: '+self.tail,out)
        self.assertNotIn('**Action items:**',out)
    def test_uncertain_owner_abstains(self):
        self.assertEqual(m.embedded_sharing_plan_excerpts(self.source(self.lead+self.tail,'Uncertain speaker'),''),[])
    def test_duplicate_abstains(self):
        s=self.source(self.lead+self.tail+'\n\n**Speaker 2:** '+self.lead+self.tail)
        self.assertEqual(m.embedded_sharing_plan_excerpts(s,''),[])
    def test_existing_full_excerpt_not_duplicated(self):
        self.assertEqual(m.embedded_sharing_plan_excerpts(self.source(self.lead+self.tail),'Speaker 1: '+self.tail),[])
    def test_complete_action_without_connector_is_not_duplicated(self):
        tail='so I am going to send the draft to you if the manager approves it.'
        s=self.source('The draft is ready '+tail)
        notes='**Action items:**\n- Speaker 1: '+tail[3:]
        self.assertEqual(m.embedded_sharing_plan_excerpts(s,notes),[])
    def test_shorter_action_does_not_hide_condition(self):
        tail='so I am going to send the draft to you if the manager approves it.'
        s=self.source('The draft is ready '+tail)
        notes='**Action items:**\n- Speaker 1: I am going to send the draft to you'
        self.assertEqual(m.embedded_sharing_plan_excerpts(s,notes),['Speaker 1: '+tail])
    def test_other_speaker_cannot_suppress_plan(self):
        tail='so I am going to send the draft to you if the manager approves it.'
        notes='**Action items:**\n- Speaker 2: '+tail[3:]
        self.assertEqual(m.embedded_sharing_plan_excerpts(self.source('The draft is ready '+tail),notes),['Speaker 1: '+tail])
    def test_context_controls(self):
        cases=[
            'If we get approval '+self.lead.lower()+self.tail,
            'Maybe '+self.lead.lower()+self.tail,
            'She said '+self.lead.lower()+self.tail,
            'For example '+self.lead.lower()+self.tail,
            '"'+self.lead+self.tail+'"',
            "'"+self.lead+self.tail+"'",
            'Imagine this example dialogue. '+self.lead+self.tail,
            'She said the following. '+self.lead+self.tail,
            'This is not a promise '+self.lead.lower()+self.tail,
            'I am rehearsing '+self.lead.lower()+self.tail,
            self.lead+self.tail+'. I changed my mind.',
            'If we get approval, can you send it?\n\n**Speaker 2:** '+self.lead+self.tail,
            self.lead+self.tail+'. Actually, I withdraw that plan.',
            self.lead+self.tail+'\n\n**Speaker 2:** Only if we get approval.',
            self.lead+"so i'm going to share with you.",
            self.lead+"so i'm going to share this one to you?",
            self.lead+"so i'm going to share this one to you but actually I will not.",
        ]
        for s in cases:
            with self.subTest(s=s):self.assertEqual(m.embedded_sharing_plan_excerpts(self.source(s),''),[])
    def test_later_maybe_remains_literal(self):
        tail="so i'm going to share this one to you and maybe we can test it later."
        self.assertEqual(m.embedded_sharing_plan_excerpts(self.source(self.lead+tail),''),['Speaker 1: '+tail])
    def test_ordinary_accepted_commitment_still_rendered(self):
        response=json.dumps(dict(summary=['The samples are ready.'],decisions=[],action_items=[],open_questions=[]))
        out=m.selected_notes(self.source('The samples are ready. I will send the draft tomorrow.'),response)
        self.assertIn('**Action items:**\n- Speaker 1: I will send the draft tomorrow.',out)
        self.assertNotIn('**Plan excerpts:**',out)

if __name__=='__main__':unittest.main()
