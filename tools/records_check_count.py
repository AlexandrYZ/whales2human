"""Recount the figures in ledger-pilot.md from records-check.csv: python3 -I tools/records_check_count.py"""
import csv
from pathlib import Path
T = list(csv.DictReader(Path(__file__).with_name('records-check.csv').open()))
hit = lambda X: f"{sum(bool(t['audit_first_fault']) for t in X)} of {len(X)}"
A = [t for t in T if t['review'] == 'approved']
print(len(T), 'reviewed commits')
print('sent back for a broken row or missing record, flagged:', hit([t for t in T if t['asked_for_record_fix']]))
print('all sent back, flagged:', hit([t for t in T if t['review'] == 'changes_requested']))
print('approved, flagged:', hit(A), '; of these for a row in a shared index table:', sum('README.md: line' in t['audit_first_fault'] for t in A))
