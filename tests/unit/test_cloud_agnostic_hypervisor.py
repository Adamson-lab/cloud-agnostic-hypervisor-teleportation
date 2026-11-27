import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../src")))

from arbitrage_control_plane.engine import evaluate_and_execute_arbitrage
from shamir_blast_radius.gf256_sharding import split_secret_gf256, reconstruct_secret_gf256, run_breach_containment_proof
from predictive_healing_loop.self_rewriter import synthesize_and_verify_opentofu_patch
from merkle_resilience_ledger.auditor import verify_ledger

class TestCloudAgnosticHypervisor(unittest.TestCase):
    def test_sub_500ms_live_teleportation_and_merkle_proof(self):
        ledger_path = os.path.join(os.path.dirname(__file__), "../../evidence/merkle-receipts/latest_teleport_ledger.json")
        res = evaluate_and_execute_arbitrage("llm-inference-vllm-prod", ram_gb=8.0, runtime_hours=6.0, ledger_output=ledger_path)
        rec = res["teleport_record"]
        self.assertEqual(rec["decision"], "TELEPORT_EXECUTED")
        self.assertTrue(rec["teleport_metrics"]["sla_500ms_passed"])
        self.assertEqual(rec["teleport_metrics"]["dropped_tcp_packets"], 0)
        self.assertTrue(verify_ledger(ledger_path))

    def test_gf256_shamir_2_of_3_breach_containment(self):
        secret = b"TOP-SECRET-SOVEREIGN-MASTER-KEY!"
        shares = split_secret_gf256(secret, threshold=2, num_shares=3)
        # Reconstruct from any pair (AWS+GCP, Azure+GCP, AWS+Azure)
        self.assertEqual(reconstruct_secret_gf256([shares[0], shares[2]]), secret)
        self.assertEqual(reconstruct_secret_gf256([shares[1], shares[2]]), secret)
        proof = run_breach_containment_proof(simulate_aws_compromise=True)
        self.assertEqual(proof["readable_plaintext_leaked_in_aws_bytes"], 0)

    def test_egress_hysteresis_blocks_unprofitable_short_migration(self):
        res = evaluate_and_execute_arbitrage("llm-inference-vllm-prod", ram_gb=64.0, runtime_hours=0.1, ledger_output=None)
        self.assertEqual(res["decision"], "HOLD_CURRENT_CLOUD")

    def test_predictive_self_rewriting_opentofu_with_tla_verification(self):
        patch = synthesize_and_verify_opentofu_patch("aws-us-east-1-h100-04", nvme_wear_pct=95, slab_leak_mb_min=200.0)
        self.assertTrue(patch["imminent_failure_predicted"])
        self.assertEqual(patch["tla_plus_invariants"]["NoDualPrimarySplitBrain"], "VERIFIED_TRUE")

if __name__ == "__main__":
    unittest.main()
