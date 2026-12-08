import unittest
import polish as p

class AdditiveFragmentTests(unittest.TestCase):
    source='The order was approved by the manager later as well. So what is the next step?'
    broken='The order was approved by the manager later.\n\nAs well. So what is the next step?'
    def test_reattaches_source_adjunct(self):
        self.assertEqual(p.repair_detached_additive_fragment(self.source,self.broken),self.source)
    def test_preserves_other_cleanup(self):
        s='Um, um, '+self.source
        self.assertEqual(p.repair_detached_additive_fragment(s,self.broken),self.source)
    def test_no_change_when_already_attached(self):
        self.assertEqual(p.repair_detached_additive_fragment(self.source,self.source),self.source)
    def test_controls_abstain(self):
        cases=[
            (self.broken,self.broken),
            ('"'+self.source+'"','"'+self.broken+'"'),
            (self.source+' Sorry, cancel that.',self.broken+' Sorry, cancel that.'),
            (self.source,self.broken.replace('approved by','rejected by')),
            (self.source+' '+self.source,self.broken+' '+self.broken),
            (self.source,self.broken.replace('As well.','As well,')),
            (self.source.replace('later as','later, as'),self.broken),
            (self.source,self.broken.replace('manager later','manager. Later')),
        ]
        for s,o in cases:
            with self.subTest(s=s,o=o):self.assertEqual(p.repair_detached_additive_fragment(s,o),o)
if __name__=='__main__':unittest.main()
