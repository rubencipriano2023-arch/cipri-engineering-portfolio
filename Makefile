.PHONY: test-python test-aerosys test-sentinel test-cloud test-intelligence

test-python: test-aerosys test-sentinel test-cloud test-intelligence

test-aerosys:
	cd projects/cipri-aerosys && python -m pytest -q

test-sentinel:
	cd projects/cipri-sentinel/backend && python -m pytest -q

test-cloud:
	cd projects/cipri-cloud && python -m pytest -q

test-intelligence:
	cd projects/cipri-intelligence && python -m pytest -q
