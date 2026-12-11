# Created and owned by Shoukhin.
"""Offline, label-boundary DNS suffix policy matching."""
import argparse
import ipaddress
import json
import re

def normalize(value):
    if not isinstance(value,str) or not value.isascii():
        raise ValueError("ASCII DNS name required")
    value=value.lower().removesuffix(".")
    if not 1<=len(value)<=253:
        raise ValueError("invalid DNS name length")
    for label in value.split("."):
        if not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?",label):
            raise ValueError("invalid host label")
    try:
        ipaddress.ip_address(value)
    except ValueError:
        return value
    raise ValueError("IP literals are not DNS host names")

def action(value):
    if value not in ("allow","deny"):
        raise ValueError("action must be allow or deny")
    return value

class Policy:
    def __init__(self,rules,default="allow"):
        self.default=action(default)
        if not isinstance(rules,list):
            raise ValueError("rule list required")
        self.rules={}
        for rule in rules:
            if not isinstance(rule,dict): raise ValueError("invalid rule")
            suffix=normalize(rule.get("suffix"))
            if suffix in self.rules: raise ValueError("duplicate normalized suffix")
            self.rules[suffix]=action(rule.get("action"))
    def evaluate(self,query):
        name=normalize(query)
        labels=name.split(".")
        for i in range(len(labels)):
            suffix=".".join(labels[i:])
            if suffix in self.rules:
                return {"query":name,"action":self.rules[suffix],"matched_suffix":suffix}
        return {"query":name,"action":self.default,"matched_suffix":None}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f: data=json.load(f)
        if not isinstance(data,dict) or not isinstance(data.get("queries"),list):
            raise ValueError("invalid inventory")
        policy=Policy(data.get("rules"),data.get("default","allow"))
        print(json.dumps([policy.evaluate(q) for q in data["queries"]],indent=2))
    except (OSError,ValueError): p.error("invalid policy or queries")
if __name__=="__main__": main()
