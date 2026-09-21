def tokenize(s):
    r=[]
    i=0;n=len(s)
    while i<n:
        c=s[i]
        if c.isspace():
            i+=1;continue
        if c.isdigit():
            j=i
            while j<n and s[j].isdigit():j+=1
            r.append(s[i:j])
            i=j;continue
        if c in "+-*/()":
            r.append(c);i+=1;continue
        raise Exception("bad char:"+c)
    return r
