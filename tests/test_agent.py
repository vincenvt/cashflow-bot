"""
Unit tests for Autonomous Cashflow Agent
"""
import unittest
import os
import sys

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from db.database import init_db, get_connection
from core.treasury import TreasuryManager
from core.scout import OpportunityScout
from core.evaluator import RiskEvaluator
from core.gateway import PaymentGateway

class TestAutonomousAgent(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        init_db(initial_capital=50.0)
        cls.treasury = TreasuryManager()

    def test_treasury_status(self):
        status = self.treasury.get_status()
        self.assertGreaterEqual(status["cash_balance"], 0.0)
        self.assertEqual(status["ticket_size"], 10.0)

    def test_scout_and_evaluate(self):
        scout = OpportunityScout()
        evaluator = RiskEvaluator()
        opps = scout.scout_new_opportunities()
        self.assertGreater(len(opps), 0)
        
        # Test evaluation logic
        is_app, rat, score = evaluator.evaluate(opps[0])
        self.assertTrue(is_app)
        self.assertGreater(score, 0)

    def test_profit_distribution_math(self):
        # Test 40/35/25 split math
        import uuid
        exp_id = f"test_exp_{uuid.uuid4().hex[:6]}"
        evaluator = RiskEvaluator()
        evaluator.register_approved_experiment({
            "id": exp_id,
            "title": "Unit Test Project",
            "niche": "Testing",
            "deliverable_type": "DIGITAL_BUNDLE",
            "target_price": 10.0,
            "estimated_token_cost": 1.0,
            "demand_score": 8.0,
            "description": "Test"
        })
        self.treasury.allocate_ticket(exp_id, amount=10.0)
        res = self.treasury.record_revenue(exp_id, amount=100.0, source_desc="Test revenue")
        
        self.assertEqual(res["owner_payout_added"], 40.0)
        self.assertEqual(res["hardware_upgrade_added"], 35.0)
        self.assertEqual(res["reinvestment_added"], 25.0)

if __name__ == "__main__":
    unittest.main()
