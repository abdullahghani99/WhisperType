import unittest
import polish

class NumericInvoiceSourceTests(unittest.TestCase):
    def test_issuer_restored_without_losing_cleanup(self):
        source = 'Could you please check this and issue an invoice to Acme from 8421. These are used speakers that we want to sell.'
        generated = 'Could you please check this and issue an invoice to Acme for 8421? These are used speakers we want to sell.'
        result, diagnostics = polish.copyedit(source, lambda *_: generated)
        self.assertEqual(result, generated.replace('for 8421', 'from 8421'))
        self.assertIn('numeric_invoice_source', diagnostics['local_repairs'])

    def test_only_relation_changes(self):
        source = 'Please issue an invoice to Acme from 8421. Can you check the serial number?'
        generated = 'Please issue an invoice to Acme for 8421. Can you check the serial number?'
        self.assertEqual(polish.restore_numeric_invoice_source(source, generated), source)

    def test_controls_abstain(self):
        base = 'Please issue an invoice to Acme from 8421.'
        cases = [
            ('Please issue an invoice to Acme for 8421.', 'Please issue an invoice to Acme for 8421.'),
            (base, base),
            (base, 'Please cancel an invoice to Acme for 8421.'),
            (base, 'Please issue an invoice to Beta for 8421.'),
            (base, 'Please issue an invoice to Acme for 8422.'),
            ('If approved, please issue an invoice to Acme from 8421.', 'If approved, please issue an invoice to Acme for 8421.'),
            ('Do not issue an invoice to Acme from 8421.', 'Do not issue an invoice to Acme for 8421.'),
            ('Please issue an invoice to Acme from 1000 to 1500.', 'Please issue an invoice to Acme for 1000 to 1500.'),
            ('Please issue an invoice to Acme from 8421, sorry, for 8421.', 'Please issue an invoice to Acme for 8421.'),
            ('She said, "'+base+'"', 'She said, "'+base.replace('from','for')+'"'),
            ("'"+base+"'", "'"+base.replace('from','for')+"'"),
            (base+' '+base, base.replace('from','for')+' '+base.replace('from','for')),
            ('Please issue an invoice to Acme from 8421.50.', 'Please issue an invoice to Acme for 8421.50.'),
            ('Please issue an invoice to Acme from 8421 euros.', 'Please issue an invoice to Acme for 8421 euros.'),
        ]
        for source, output in cases:
            with self.subTest(source=source, output=output):
                self.assertEqual(polish.restore_numeric_invoice_source(source, output), output)

    def test_cleanup_of_real_amount_stays_available(self):
        source = 'Um, please issue an invoice to Acme for 8421. These are, uh, used speakers.'
        output = 'Please issue an invoice to Acme for 8421. These are used speakers.'
        result, _ = polish.copyedit(source, lambda *_: output)
        self.assertEqual(result, output)

if __name__ == '__main__': unittest.main()
