"""Toy SFT and DPO numerical assertions; not paper reproduction."""
import math
sft=lambda p:-math.log(p)
def dpo(w,l,rw,rl,b=1):
 m=b*(math.log(w/rw)-math.log(l/rl));return math.log1p(math.exp(-m))
assert math.isclose(sft(.2),1.6094379124341003)
assert sft(.7)<sft(.2)
assert dpo(.5,.4,.2,.5)<math.log(2)
print('pass')
