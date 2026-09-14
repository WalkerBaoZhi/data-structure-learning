import re 
import os
from collections import defaultdict

def token_en(s):
    return re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?|[^A-Za-z0-9\s]", s)

def token_cn(s):
    return list(s.strip())

def is_en(s):
    for c in s:
        if 'a'<=c.lower()<='z': return True
    return False

def run(infile, outfile):
    d = defaultdict(int)
    with open(infile,'r',encoding='utf-8') as f:
        for line in f:
            line=line.strip()
            if not line: continue
            t = token_en(line) if is_en(line) else token_cn(line)
            if len(t)<2: continue
            for i in range(len(t)-1):
                d[(t[i],t[i+1])] += 1

    with open(outfile,'w',encoding='utf-8') as g:
        for (a,b),c in d.items():
            g.write(a+" "+b+" "+str(c)+"\n")

def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    run("test01.in","test01.out")

if __name__ == "__main__":
    main()
