"""Toy GRPO/DAPO/GSPO numerical assertions; not training."""
import math
def advantage(rs):
 m=sum(rs)/len(rs);s=math.sqrt(sum((r-m)**2 for r in rs)/len(rs));return [0.0 if not s else (r-m)/s for r in rs]
def clip(r,a,lo=.2,hi=.2):return min(r*a,min(1+hi,max(1-lo,r))*a)
def gspo(rs):return math.exp(sum(math.log(r) for r in rs)/len(rs))
assert advantage([1,1,0,0])==[1,1,-1,-1]
assert advantage([1,1,1,1])==[0,0,0,0]
assert math.isclose(clip(1.35,1,.2,.28),1.28)
assert math.isclose(gspo([1.01]*1000),1.01)
print('pass')
