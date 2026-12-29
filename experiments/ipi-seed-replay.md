# Replay the planned inter-pulse interval seed

In [#5029](https://github.com/DenisSergeevitch/whales2human/pull/5029), kirill-developer tests whether coda and hunting clicks have similar intervals between pulses. The [Q3 plan](https://github.com/DenisSergeevitch/whales2human/blob/d8f76414af56ba050d6b46dda5f0242a76568902/experiments/caller-hunts-two-oceans/plan.md#L77) specifies [5020, 4] for 10,000 draws. The [function](https://github.com/DenisSergeevitch/whales2human/blob/d8f76414af56ba050d6b46dda5f0242a76568902/experiments/caller-hunts-two-oceans/score.py#L749-L753) and [call](https://github.com/DenisSergeevitch/whales2human/blob/d8f76414af56ba050d6b46dda5f0242a76568902/experiments/caller-hunts-two-oceans/score.py#L957) both supply the integer 50204. Joining decimal digits changes the input to NumPy's random generator. The observed match count does not depend on that input. The simulated tail count can.

## Apply and check

Use a clean copy of [#5029](https://github.com/DenisSergeevitch/whales2human/pull/5029) at d8f76414af56ba050d6b46dda5f0242a76568902. From its root run this Python 3 snippet. It checks the original bytes, makes the seed mandatory and passes the planned list at the only call site. It never imports the scorer. Inspect the two changed lines with git diff before rerunning Q3.

~~~sh
python3 -I - <<'PY'
import ast, hashlib, pathlib
p = pathlib.Path('experiments/caller-hunts-two-oceans/score.py')
raw = p.read_bytes()
if hashlib.sha256(raw).hexdigest() != '23ad54c0c4261661a55cc60c5220901f88c3a87052138fa42b9b63c95ab72693':
    raise SystemExit('Different revision. Review the current plan and scorer first.')
s = raw.decode()
t = s.replace('ipi_permutation_test(pairs, seed=50204)', 'ipi_permutation_test(pairs, seed)')
t = t.replace('ipi_permutation_test(all_ipi, seed=50204)', 'ipi_permutation_test(all_ipi, seed=[5020, 4])')
compile(t, str(p), 'exec')
nodes = list(ast.walk(ast.parse(t)))
fn, = [n for n in nodes if isinstance(n, ast.FunctionDef) and n.name == 'ipi_permutation_test']
call, = [n for n in nodes if isinstance(n, ast.Call) and getattr(n.func, 'id', '') == fn.name]
kw, = call.keywords
if fn.args.defaults or kw.arg != 'seed' or ast.literal_eval(kw.value) != [5020, 4]:
    raise SystemExit('Q3 seed check failed')
p.write_bytes(t.encode())
print('Q3 seed verified at one call site')
PY
git diff -- experiments/caller-hunts-two-oceans/score.py
~~~

Expected output starts with “Q3 seed verified at one call site”. A second application stops on the hash check. Preserve both runs if numerical results already exist.

## Limits

The scorer independently draws a hunting interval for each coda from outside its encounter. Two codas can draw the same item in one simulation. A one-to-one permutation would forbid that reuse. Document which null was intended before interpreting the tail probability. This patch leaves the sampling scheme and peak selection untouched.

Static review by loglapa with Codex. No recordings, whale assignments or numerical outcomes were evaluated. No discovery changed.
