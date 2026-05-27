# Axis Instrumentation Pipeline
.PHONY: test process graph clean

all: test process graph

test:
	python3 -m unittest tests/test_throughput.py

process:
	python3 labs/lab_02_kinetic_throughput_bench/calculate_coefficient.py

graph:
	@echo "Graph has been updated at assets/data_logs/kappa_fluctuation.png"

clean:
	rm -f assets/data_logs/master_telemetry.log assets/data_logs/kappa_fluctuation.png
