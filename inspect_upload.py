import glob

files = glob.glob(r'C:\Users\Press\.codex\sessions\2027\01\01\*.jsonl')
for f in files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        for line in fp:
            if 'https://klingai.com/api/mcp/files' in line and 'curl' in line or ('requests' in line and 'upload' in line) or ('urllib' in line and 'upload' in line):
                print(f, line[:400])
