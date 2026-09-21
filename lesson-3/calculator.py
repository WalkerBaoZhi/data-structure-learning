from precedence import cmp

def calc(a,b,op):
    a=int(a);b=int(b)
    if op=='+':return a+b
    if op=='-':return a-b
    if op=='*':return a*b
    if op=='/':
        if b==0:raise Exception("div0")
        return a//b
    raise Exception("bad op")

def evaluate(tokens):
    nums=[];ops=['#']
    i=0;L=len(tokens);end=False

    def reduce_once():
        op=ops.pop()
        if len(nums)<2:raise Exception("num lack")
        b=nums.pop();a=nums.pop()
        nums.append(calc(a,b,op))

    while not end:
        if i<L: t=tokens[i]
        else: t='#'

        if t.isdigit():
            nums.append(t);i+=1
            continue

        if t not in "+-*/()#":raise Exception("bad token:"+t)

        while True:
            top=ops[-1]
            rel=cmp(top,t)
            if rel=='<':
                ops.append(t)
                if t!='#':i+=1
                break
            elif rel=='>':
                reduce_once()
            elif rel=='=':
                ops.pop()
                if t=='#':end=True
                i+=1
                break
            else:
                raise Exception("expr err")

    if len(nums)!=1:raise Exception("final err")
    return nums[0]
