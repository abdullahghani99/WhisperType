import json
import unittest
import meeting_quality as q

class ReceiptConditionTests(unittest.TestCase):
    def render(self, text, actions=None):
        return q.selected_notes(q.passages(text), json.dumps({'summary':['The checklist was discussed.'],'decisions':[],'action_items':actions or [],'open_questions':[]}))

    def test_full_condition_and_second_receipt_preserved(self):
        text='Once we receive the checklist, we will share the declaration and submit it once we receive your signed letter.'
        out=self.render('**Mira:** '+text)
        self.assertIn('**Action items:**\n- Mira: '+text,out)
        self.assertIn('The checklist was discussed.',out)

    def test_singular_and_existing_cleanup(self):
        text='Once I receive the draft, I will review the figures.'
        self.assertIn('Mira: '+text,self.render('**Mira:** '+text))
        existing='We will share the declaration.'
        self.assertIn('Mira: '+existing,self.render('**Mira:** '+existing))

    def test_selected_short_excerpt_is_extended_without_duplication(self):
        text='Once we receive the checklist, we will share the declaration.'
        out=self.render('**Mira:** '+text,['we will share the declaration.'])
        self.assertEqual(out.count('share the declaration'),1)
        self.assertIn(text,out)

    def test_unsafe_receipt_forms_abstain(self):
        cases=[
            '**Uncertain speaker:** Once we receive the checklist, we will share the declaration.',
            '**Mira:** Once we receive the checklist, we will share the declaration?',
            '**Mira:** "Once we receive the checklist, we will share the declaration."',
            '**Mira:** Once we receive the checklist, we will share the declaration. I withdraw that promise.',
            '**Mira:** Once we receive the checklist, we will share the declaration. Actually, we will not share the declaration.',
            '**Leo:** Imagine this dialogue as an example.\n\n**Mira:** Once we receive the checklist, we will share the declaration.',
            '**Mira:** She said this yesterday. Once we receive the checklist, we will share the declaration.',
            '**Mira:** Once we receive the checklist, we will share the declaration.\n\n**Leo:** Once we receive the checklist, we will share the declaration.',
        ]
        for text in cases:
            with self.subTest(text=text):
                source=q.passages(text)
                self.assertTrue(all(not q.receipt_condition_commitment_body(source,i)for i in range(len(source))))
                self.assertNotIn('**Action items:**',self.render(text))
                self.assertNotIn('**Action items:**',self.render(text,['Once we receive the checklist, we will share the declaration.']))

    def test_predictions_negations_and_incomplete_objects_not_promoted(self):
        for tail in ['be ready.','not share the declaration.','send you.']:
            with self.subTest(tail=tail):
                self.assertNotIn('**Action items:**',self.render('**Mira:** Once we receive the checklist, we will '+tail))
                self.assertNotIn('**Action items:**',self.render('**Mira:** Once we receive the checklist, we will '+tail,['Once we receive the checklist, we will '+tail]))

if __name__=='__main__':unittest.main()
