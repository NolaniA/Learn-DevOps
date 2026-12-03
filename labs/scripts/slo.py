import argparse
from decimal import Decimal
p=argparse.ArgumentParser(); p.add_argument('--total',type=int,required=True); p.add_argument('--failed',type=int,required=True); p.add_argument('--target',type=Decimal,required=True); a=p.parse_args()
if not 0<=a.failed<=a.total or a.total<=0 or not 0<a.target<=100: p.error('invalid input')
budget=Decimal(a.total)*(100-a.target)/100
print(f'Availability: {Decimal(100)*(a.total-a.failed)/a.total:.4f}%\nAllowed failures: {budget:g}\nRemaining budget: {budget-a.failed:g}')
