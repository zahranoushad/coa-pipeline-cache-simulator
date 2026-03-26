from pipeline_sim import simulate_pipeline
from cache_sim import simulate_cache

instructions = [
    "LOAD R1, A",
    "ADD R2, R1, R3",
    "SUB R4, R2, R5",
    "STORE R4, B"
]

memory_blocks = [12, 45, 12, 67, 89, 45, 12, 90]

print("\n====================================")
print("   CPU PERFORMANCE SIMULATOR")
print("====================================")

print("\n===== PIPELINE SIMULATION =====")
simulate_pipeline(instructions)

print("\n===== CACHE MEMORY SIMULATION =====")
simulate_cache(memory_blocks, cache_size=4)

print("\n====================================")
print("   SIMULATION COMPLETED")
print("====================================")