.PHONY: demo test verify lint clean

demo:
	python3 src/arbitrage_control_plane/engine.py --workload llm-inference-vllm-prod --ram-gb 8 --runtime-hours 6
	python3 src/shamir_blast_radius/gf256_sharding.py --simulate-aws-root-compromise
	python3 src/predictive_healing_loop/self_rewriter.py --node aws-us-east-1-h100-04 --nvme-wear-pct 94 --slab-leak-mb-min 185

test:
	python3 -m unittest discover -s tests -p "test_*.py" -v

verify:
	python3 src/merkle_resilience_ledger/auditor.py --ledger evidence/merkle-receipts/latest_teleport_ledger.json

lint:
	python3 -m py_compile src/arbitrage_control_plane/engine.py src/criu_state_teleporter/teleporter.py src/shamir_blast_radius/gf256_sharding.py src/predictive_healing_loop/self_rewriter.py src/merkle_resilience_ledger/auditor.py

clean:
	rm -rf __pycache__ */__pycache__ */*/__pycache__
