"""Fixed, resolver-free test input record for the inherited-image fixture."""
import hashlib
import json
import sys
from pathlib import Path

from runtime_lock import SCHEMA_VERSION, plan_digest

plan, requirements, lock, inputs = map(Path, sys.argv[1:])
requirements.write_text("# Generated from source Requires-Dist for this target environment.\nexternal==2.0\n")
lock.write_text("external==2.0 --hash=sha256:" + hashlib.sha256(b"external fixture distribution").hexdigest() + "\n")
inputs.write_text(json.dumps({"schema_version": SCHEMA_VERSION,
    "plan_sha256": plan_digest(json.loads(plan.read_text()), lock.read_text()),
    "requirements_sha256": hashlib.sha256(requirements.read_bytes()).hexdigest(),
    "lock_sha256": hashlib.sha256(lock.read_bytes()).hexdigest()}))
