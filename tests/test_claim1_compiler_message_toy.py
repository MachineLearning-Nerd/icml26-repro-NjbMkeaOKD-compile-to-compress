import json, subprocess, sys
subprocess.run([sys.executable,'src/claim1_compiler_message_toy.py'],check=True)
d=json.load(open('outputs/claim1_compiler_message_toy/summary.json'))
assert d['localized_messages_with_line_alignment']==2
assert d['appended_messages_with_line_alignment']==0
assert d['verdict']=='toy'
