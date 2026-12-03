import unittest,json
import meeting_quality as q

class WeightFeeQualificationTests(unittest.TestCase):
    source='**Alex:** We have no weight limit, but if a parcel exceeds 30 kg in Region A we check its weight. We will calculate an extra fee based on its weight.'
    summary='The service has no weight limits.'
    def repair(self,source=None,summary=None):
        return q.retain_weight_fee_qualification(q.passages(source or self.source),summary or self.summary)
    def test_exact_qualified_quote(self):
        out=self.repair();self.assertIn('Alex said:',out);self.assertIn('if a parcel exceeds 30 kg in Region A',out);self.assertIn('extra fee based on its weight.',out)
    def test_already_qualified(self):
        s='There are no weight limits, but extra fees apply.';self.assertEqual(self.repair(summary=s),s)
    def test_idempotent(self):
        out=self.repair();self.assertEqual(self.repair(summary=out),out)
    def test_negated_fee(self):
        self.assertEqual(self.repair(self.source.replace('We will calculate','We will not calculate')),self.summary)
    def test_different_speakers(self):
        self.assertEqual(self.repair(self.source.replace('We will','\n\n**Blair:** We will')),self.summary)
    def test_unknown_speaker(self):
        self.assertEqual(self.repair(self.source.replace('Alex','Uncertain speaker')),self.summary)
    def test_retraction(self):
        self.assertEqual(self.repair(self.source+' Correction: we waived that fee.'),self.summary)
    def test_hypothetical(self):
        self.assertEqual(self.repair(self.source.replace('We have','Suppose we offered this service. We have')),self.summary)
    def test_distinct_services(self):
        self.assertEqual(self.repair(self.source+' These are different services.'),self.summary)
    def test_ambiguous_duplicate(self):
        self.assertEqual(self.repair(self.source+'\n\n'+self.source.replace('Alex','Blair')),self.summary)
    def test_historical_service_scope(self):
        src=self.source+' That describes our old service only. Our new service has no weight-related fees.'
        s='Our new service has no weight limits.'
        self.assertEqual(self.repair(src,s),s)
    def test_length_preserves_summary(self):
        s='Context '*140+self.summary;self.assertEqual(self.repair(summary=s),s)
    def test_renderer_preserves_commitment(self):
        src=self.source+'\n\n**Blair:** I will send the rate card tomorrow.'
        raw=json.dumps({'summary':[self.summary],'decisions':[],'action_items':['I will send the rate card tomorrow.'],'open_questions':[]})
        out=q.selected_notes(q.passages(src),raw);self.assertIn('Alex said:',out);self.assertIn('Blair: I will send the rate card tomorrow.',out)
if __name__=='__main__':unittest.main()
