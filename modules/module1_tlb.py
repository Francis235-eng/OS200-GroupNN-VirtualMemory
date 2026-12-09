# Author: Elisha Sedudzi Norvor | Index: 225CS0200017 | Module 1: Paging Address Translation with TLB

from collections import OrderedDict

def simulate_tlb_translation(
    logical_addresses: list[int],
    page_size: int,
    page_table: dict[int, int],
    tlb_size: int = 4,
    tlb_access_ns: float = 10.0,
    memory_access_ns: float = 100.0,
) -> dict:
    steps = []
    for idx, logical_addr in enumerate(logical_addresses, start=1):
        page_num = logical_addr // page_size
        offset = logical_addr % page_size
        steps.append({
            "Step": idx,
            "Logical Address": logical_addr,
            "Page #": page_num,
            "Offset": offset,
        })
    return {"steps": steps}