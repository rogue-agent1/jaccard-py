#!/usr/bin/env python3
"""Jaccard similarity between text documents."""
import re,argparse
def tokenize(text): return set(re.findall(r'\b\w+\b',text.lower()))
def jaccard(a,b): return len(a&b)/len(a|b) if a|b else 0
def main():
    p=argparse.ArgumentParser();p.add_argument("file1");p.add_argument("file2")
    p.add_argument("--shingle",type=int,default=0)
    a=p.parse_args()
    if a.shingle:
        w1=re.findall(r'\b\w+\b',open(a.file1).read().lower())
        w2=re.findall(r'\b\w+\b',open(a.file2).read().lower())
        s1=set(tuple(w1[i:i+a.shingle]) for i in range(len(w1)-a.shingle+1))
        s2=set(tuple(w2[i:i+a.shingle]) for i in range(len(w2)-a.shingle+1))
        sim=jaccard(s1,s2)
    else: sim=jaccard(tokenize(open(a.file1).read()),tokenize(open(a.file2).read()))
    print(f"Jaccard similarity: {sim:.4f}")
if __name__=="__main__": main()
