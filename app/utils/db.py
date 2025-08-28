from dataclasses import dataclass, field

@dataclass
class _DB:
    parcels: dict = field(default_factory=dict)
    audit: dict = field(default_factory=dict)

db = _DB()
