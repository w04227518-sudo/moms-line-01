import os
out = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
os.makedirs(out, exist_ok=True)
line = "If your friends jumped off a bridge, would you jump too?"
with open(os.path.join(out, 'entry.txt'), 'w', encoding='utf-8') as f:
    f.write(line)
