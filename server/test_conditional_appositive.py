import unittest
import polish as p

class ConditionalAppositiveTests(unittest.TestCase):
    source='If it is self-managed, the gateway, why do we need to email support?'
    output='If it is self-managed, why do we need to email support?'
    def test_referent_restored(self):
        self.assertEqual(p.restore_conditional_appositive_referent(self.source,self.output),self.source)
    def test_past_predicate_and_multiword_referent(self):
        s='If it was already damaged, the network cable, why did we use it?'
        o='If it was already damaged, why did we use it?'
        self.assertEqual(p.restore_conditional_appositive_referent(s,o),s)
    def test_pipeline_preserves_independent_filler_cleanup(self):
        s='Um, please keep the original logs for tomorrow. '+self.source
        o='Please keep the original logs for tomorrow. '+self.output
        result,diag=p.copyedit(s,lambda *_:o)
        self.assertEqual(result,'Please keep the original logs for tomorrow. '+self.source)
        self.assertIn('conditional_appositive',diag['local_repairs'])
    def test_controls(self):
        s,o=self.source,self.output
        pairs=[(s,s),(o,o),(s,o.replace('we','you')),(s,o.replace('self-managed','damaged')),
               (s,o[:-1]+'.'),(s,'If the gateway is self-managed, why do we need to email support?'),
               ('The gateway is configured. '+s,'The gateway is configured. '+o),
               ('She said, "'+s+'"','She said, "'+o+'"'),("'"+s+"'","'"+o+"'"),
               (s+' Sorry, ignore that.',o),(s+' Actually, the router.',o),
               (s+' '+s,o),(s,o+' '+o),('If it is damaged, the cable, why do we','If it is damaged, why do we'),
               ('If it is old, the router, why use it? '+s,'If it is old, why use it? '+o),
               ('If it is old, the router, or the modem, why use it?','If it is old, why use it?'),
               ('If it is damaged, the cable, sorry, the adapter, why use it?','If it is damaged, the adapter, why use it?')]
        for source,output in pairs:
            with self.subTest(source=source,output=output):self.assertEqual(p.restore_conditional_appositive_referent(source,output),output)
    def test_ordinary_cleanup_remains(self):
        s='Um, please check the cable and send the report tomorrow.';o='Please check the cable and send the report tomorrow.'
        self.assertEqual(p.copyedit(s,lambda *_:o)[0],o)

if __name__=='__main__':unittest.main()
