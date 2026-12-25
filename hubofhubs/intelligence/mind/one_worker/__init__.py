"""One Record, Read and Written by One Worker: one model in one conversation decides, calls operations and writes, and a check reads the reply against the record."""
from hubofhubs.intelligence.mind.one_worker.parts import Reader, one_worker_parts, parts_for_tiers

__all__ = ("Reader", "one_worker_parts", "parts_for_tiers")
