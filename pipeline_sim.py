def simulate_pipeline(instructions):
    stages = ["IF", "ID", "EX", "MEM", "WB"]
    n = len(instructions)

    print("\n==============================")
    print(" PIPELINE SIMULATION ")
    print("==============================")

    # Clean instruction parsing
    parsed = []
    for instr in instructions:
        parts = instr.replace(",", "").split()
        parsed.append(parts)

    table = []
    max_cycles = 50

    # Track dependencies
    prev_dest = None
    prev_op = None

    for i in range(n):
        row = [" " for _ in range(max_cycles)]

        start = i  # ALWAYS sequential start (important fix)

        op = parsed[i][0]
        dest = parsed[i][1] if len(parsed[i]) > 1 else None
        srcs = parsed[i][2:] if len(parsed[i]) > 2 else []

        # Default stage placement
        for j, stage in enumerate(stages):
            row[start + j] = stage

        # =========================
        # 🔴 LOAD-USE HAZARD
        # =========================
        if prev_op == "LOAD" or prev_op == "LW":
            if prev_dest and prev_dest in srcs:
                # Insert 1 stall between ID and EX
                row[start + 2] = "ST"
                row[start + 3] = "EX"
                row[start + 4] = "MEM"
                row[start + 5] = "WB"

        # =========================
        # 🔵 BRANCH (basic flush)
        # =========================
        if op in ["BEQ", "BNE"]:
            row[start + 2] = "FL"
            row[start + 3] = "FL"

        table.append(row)

        prev_dest = dest
        prev_op = op

    # Calculate total cycles
    last_cycle = 0
    for row in table:
        for i in range(len(row)):
            if row[i] != " ":
                last_cycle = max(last_cycle, i)

    total_cycles = last_cycle + 1

    print(f"\nTotal Instructions: {n}")
    print(f"Total Pipeline Stages: {len(stages)}")
    print(f"Total Clock Cycles Required: {total_cycles}")

    print("\nPipeline Execution Table:\n")

    # Header
    print(" " * 15, end="")
    for c in range(total_cycles):
        print(f"C{c+1}".ljust(4), end="")
    print()

    # Print table
    for i, row in enumerate(table):
        print(f"Instruction {i+1}".ljust(15), end="")
        for j in range(total_cycles):
            print(row[j].ljust(4), end="")
        print()

    print("\n====================================")
    print(" Pipeline simulation completed ")
    print("====================================")