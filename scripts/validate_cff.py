"""Validate the public citation record against an independently obtained CFF schema."""
import sys,hashlib,json,yaml,jsonschema
from pathlib import Path
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=='0b8d22140da702d766df318dcff3a91af2f39521298dcf36d76315fd99cc169b'
data=yaml.safe_load(Path('CITATION.cff').read_text())
jsonschema.Draft7Validator(json.loads(p.read_bytes()),format_checker=jsonschema.FormatChecker()).validate(data)
assert data['abstract'].strip()==Path('ABSTRACT.md').read_text().split('\n',1)[1].replace('**','').strip()
assert data['authors']==[{'name':'ChatGPT 6.3 Astra'}]
print('Official CFF 1.2.0 schema, author name and abstract passed')
