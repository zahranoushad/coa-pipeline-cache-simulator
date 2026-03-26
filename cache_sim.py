def simulate_cache(memory_blocks, cache_size):
    """
    Direct-Mapped Cache Simulation (Improved)

    Features:
    - Valid bit
    - Tag calculation
    - Realistic cache structure
    """

    # Cache structure: each entry = {valid, tag}
    cache = [{"valid": False, "tag": None} for _ in range(cache_size)]

    hits = 0
    misses = 0

    print("\n==============================")
    print(" CACHE MEMORY SIMULATION ")
    print("==============================")

    print(f"\nCache Size: {cache_size}")
    print(f"Memory Access Sequence: {memory_blocks}")

    print("\nAccess Results:\n")

    for block in memory_blocks:
        index = block % cache_size
        tag = block // cache_size

        line = cache[index]

        if line["valid"] and line["tag"] == tag:
            hits += 1
            print(f"Block {block} → HIT (Index: {index}, Tag: {tag})")
        else:
            misses += 1
            cache[index] = {"valid": True, "tag": tag}
            print(f"Block {block} → MISS → Stored at Index {index} (Tag: {tag})")

    total = hits + misses
    hit_ratio = hits / total if total > 0 else 0

    print("\n==============================")
    print(" CACHE PERFORMANCE ")
    print("==============================")

    print(f"Total Accesses : {total}")
    print(f"Cache Hits     : {hits}")
    print(f"Cache Misses   : {misses}")
    print(f"Hit Ratio      : {hit_ratio:.2f}")

    print("\nFinal Cache State:")
    for i, line in enumerate(cache):
        print(f"Index {i}: Valid={line['valid']}, Tag={line['tag']}")

    print("\n====================================")
    print(" Cache simulation completed ")
    print("====================================")