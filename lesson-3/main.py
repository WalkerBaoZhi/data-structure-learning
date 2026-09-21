from tokenizer import tokenize
from calculator import evaluate

def main():
    s=input("input:")
    try:
        t=tokenize(s)
        print(evaluate(t))
    except Exception as e:
        print("Error:",e)

if __name__=="__main__":
    main()
