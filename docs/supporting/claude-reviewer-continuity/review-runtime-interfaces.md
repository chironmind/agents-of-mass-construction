---
type: supporting
summary: Exact unchanged reviewer adapter interfaces used by the RC2 plan review driver.
---

Source: codex/scripts/amc_review.py at 20f9e976; full SHA256 6da42d8a03946929beb22bf549b991d6cea71aaaa89b02ea69a42704a7efa4c9.

LINES 1-22; excerpt SHA256 26cf2f9ab84d5e45f9450094a5d944caaecee4e5bf0f2e1949a187ab61a7d571

#!/usr/bin/env python3
"""Independent review with usage-only native fallback (RULE-3, RULE-12, RULE-17)."""
import argparse
import fcntl
import hashlib
import json
import os
import re
import shutil
import signal
import shlex
import subprocess
import sys
import time
import uuid
from pathlib import Path

from amc_core import CheckError, validate_reply, load_settings, review_policy
from amc_paths import COMMON_ROOT
from amc_package import identity
from amc_state import PLUGIN_ROOT, atomic_json, common_dir, git, settings
from amc_evidence import Execution, inside, owner, private_text


LINES 157-164; excerpt SHA256 c06c7afec29cfefbcd12d3a319e5a1e6531448946c44b2b0519099058d9e9649

def bind_submission(execution, reply, full):
    """Bind the adapter's exact instructions, full packet and validated structured reply."""
    binding = {'attempt_id': execution.id,
               'instructions_sha256': hashlib.sha256((execution.path/'instructions.md').read_bytes()).hexdigest(),
               'packet_sha256': hashlib.sha256(full.encode()).hexdigest(),
               'reply_sha256': review_policy.policy_hash(reply)}
    execution.update(execution.data['state'], submission=binding)
    return binding


LINES 367-386; excerpt SHA256 3f6bf37fd9736004d32d7d3acdea2faa608d4554e112f0197184af665893bf76

def reviewer_cwd(execution):
    # No inputs or logs live here. Claude's own repository detection ignores Git ceilings.
    base = Path.home() / '.local/share/amc/reviewer-cwd'
    base = base.resolve()
    if any((p / '.git').exists() for p in (base, *base.parents)):
        raise ValueError('Reviewer execution directory must be outside every Git repository')
    base.mkdir(parents=True, exist_ok=True, mode=0o700)
    directory = base / (execution.id + '-' + uuid.uuid4().hex[:8])
    directory.mkdir(mode=0o700)
    env = {k: v for k, v in os.environ.items()
           if k not in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_COMMON_DIR', 'GIT_INDEX_FILE')}
    env.update(PWD=str(directory), GIT_CEILING_DIRECTORIES=str(base))
    runtime = execution.path / 'runtime'
    runtime.mkdir(mode=0o700)
    env['TMPDIR'] = str(runtime)
    if subprocess.run(['git', 'rev-parse', '--is-inside-work-tree'], cwd=directory, env=env,
                      capture_output=True).returncode == 0:
        raise ValueError('Reviewer can discover a Git repository')
    execution.update('prepared', reviewer_cwd=str(directory))
    return directory, env


LINES 612-617; excerpt SHA256 b786688a1673b99bf8a0add44e42d010111e70df88e34da9e2dec6459c4cd2c6

def forbidden_review_sessions(root):
    from amc_usage import read_ledger
    result={sid for sid,row in read_ledger(root)['sessions'].items()
            if row.get('role') in ('orchestrator','writer','design_writer','checker','builder','scout')}
    result.update(x for x in (os.environ.get('CODEX_THREAD_ID'),os.environ.get('CODEX_SESSION_ID')) if x)
    return sorted(result)

