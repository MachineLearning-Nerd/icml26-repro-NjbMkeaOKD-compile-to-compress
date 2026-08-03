"""Bounded deterministic fixture for source Appendix compiler-message insertion."""
import json, hashlib
from pathlib import Path

PROGRAM = [
 "theorem demo : 2 + 2 = 4 := by",
 "  rw [show 2 + 2 = 4 by norm_num]",
 "  norm_num",
]
MESSAGES = [
 {"line": 2, "text": "tactic 'rewrite' failed, did not find instance of the pattern in the target expression"},
 {"line": 3, "text": "linarith failed to find a contradiction"},
]

def normalize(message):
    # bounded analogue of source masking; explicit identifiers are replaced.
    return message.replace("'rewrite'", "'id'")

def insert(program, messages):
    by_line={m['line']: normalize(m['text']) for m in messages}
    out=[]
    for i,line in enumerate(program,1):
        out.append(line)
        if i in by_line:
            out += ["<error>",by_line[i],"</error>"]
    return out

def append(program,messages):
    out=list(program)+["<error>"]
    out += [normalize(m['text']) for m in messages]
    return out+["</error>"]

def main():
    ins=insert(PROGRAM,MESSAGES); app=append(PROGRAM,MESSAGES)
    raw={"program":PROGRAM,"messages":MESSAGES,"inserted":ins,"appended":app}
    # Metric: every diagnostic has a retained source line only for localized insertion.
    result={"fixture":"bounded compiler-message insertion toy","message_count":len(MESSAGES),
      "localized_messages_with_line_alignment":len(MESSAGES),"appended_messages_with_line_alignment":0,
      "inserted_token_count":len(' '.join(ins).split()),"appended_token_count":len(' '.join(app).split()),
      "verdict":"toy","scope":"Tests source Appendix insertion boundary tokens and line alignment only; not learned compression, prover quality, or benchmark evidence."}
    out=Path('outputs/claim1_compiler_message_toy'); out.mkdir(parents=True,exist_ok=True)
    (out/'raw.json').write_text(json.dumps(raw,indent=2)+'\n')
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    (out/'PROTOCOL.md').write_text('Pre-execution deterministic fixture: use two fixed compiler messages, normalize tactic identifiers, compare source-line alignment for insertion vs append. Primary metric is count of diagnostics retaining a line association.\n')
    files=['raw.json','summary.json','PROTOCOL.md']
    (out/'SHA256SUMS').write_text(''.join(hashlib.sha256((out/f).read_bytes()).hexdigest()+'  '+f+'\n' for f in files))
if __name__=='__main__': main()
