import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_payload_honeypot.core import HoneypotManager

class TestHP(unittest.TestCase):
    def test_deploy(self):
        h=HoneypotManager()
        r=h.deploy("open_wifi")
        self.assertEqual(r["status"],"deployed")
    def test_report(self):
        h=HoneypotManager()
        interactions=[{"client":"AA:BB:CC:DD:EE:FF","action":"connect"},{"client":"AA:BB:CC:DD:EE:FF","action":"browse"}]
        r=h.generate_report(interactions)
        self.assertEqual(r["unique_clients"],1)

if __name__=="__main__": unittest.main()
