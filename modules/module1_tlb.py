def simulate_tlb_translation(
    logical_addresses: list[int],
    page_size: int,
    page_table: dict[int, int],
    tlb_size: int = 4,
    tlb_access_ns: float = 10.0,
    memory_access_ns: float = 100.0,
) -> dict:
    steps = []
    page_faults = 0

    for idx, logical_addr in enumerate(logical_addresses, start=1):
        page_num = logical_addr // page_size
        offset = logical_addr % page_size

        if page_num in page_table:
            frame_num = page_table[page_num]
            physical_addr = (frame_num * page_size) + offset
            status = "Page Table Hit"
        else:
            frame_num = None
            physical_addr = None
            status = "Page Fault (Not in Page Table)"
            page_faults += 1

        steps.append({
            "Step": idx,
            "Logical Address": logical_addr,
            "Page #": page_num,
            "Offset": offset,
            "Status": status,
            "Frame #": frame_num if frame_num is not None else "N/A",
            "Physical Address": physical_addr if physical_addr is not None else "Fault",
        })

    return {"steps": steps, "page_faults": page_faults}