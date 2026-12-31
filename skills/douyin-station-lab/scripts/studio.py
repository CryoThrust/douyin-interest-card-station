"""Read-only review of candidate history and production cost."""
import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import urlsplit
import unicodedata

def rows(path, header):
    with path.open(encoding="utf-8-sig",newline="") as f:
        table=csv.reader(f,strict=True)
        if next(table,None)!=header.split():
            raise ValueError("请按模板填写 " + header)
        for i,row in enumerate(table,2):
            if not row:
                continue
            if len(row)!=len(header.split()) or not all(s.strip() for s in row):
                raise ValueError(f"第{i}行缺项，请核对列数，未知费用用 ?")
            yield [s.strip() for s in row]

def norm(s):
    return ''.join(unicodedata.normalize("NFKC",s).lower().split())

def shortlist(path):
    seen={}
    for title,link,genre,action,goal,decision,status in rows(path,"名称 来源 类型 操作 目标 取舍 状态"):
        keys=[('玩法相似',norm(action),norm(goal),norm(decision))]
        if link not in ('原创','未知'):
            u=urlsplit(link)
            if u.scheme not in ('https','http') or not u.hostname:
                raise ValueError("来源请填网页地址、原创或未知")
            host=u.hostname.removeprefix("www.")
            last=u.path.rstrip('/').split('/')[-1]
            keys.append(('来源重复',host,last if host=='astrocade.com' and '/games/' in u.path else u.path.rstrip('/')))
        matches=[k[0]+" → "+seen[k] for k in reversed(keys) if k in seen]
        if status=='候选':
            print(title,genre,'，'.join(matches) or '未发现同键记录，仍需试玩')
        for k in keys:
            seen.setdefault(k,title)

def money(s):
    v=Decimal(s)
    if not v.is_finite() or v<0:
        raise ValueError("请使用非负金额或数量")
    return v

def cost(path):
    totals={}
    for item,currency,price,units,limit,used in rows(path,"项目 币种 单价 每轮数量 最多轮数 已用数量"):
        currency=currency.upper()
        if not limit.isdecimal() or int(limit)<1:
            raise ValueError("最多轮数必须为正整数")
        cap=money(units)*int(limit)
        qty=money(used)
        group=totals.setdefault(currency,[Decimal(0),Decimal(0),0])
        if qty>cap:
            print(item,"已超计划数量，先暂停追加")
        if price=='?':
            group[2]+=1
            print(item,"待查报价，未计入金额")
            continue
        unit=money(price)
        group[0]+=unit*cap
        group[1]+=unit*qty
        print(item,currency,"计划",unit*cap,"已用估算",unit*qty)
    for cur,(budget,spent,unknown) in totals.items():
        print(cur,"已知计划合计",budget,"已用估算",spent,"差额",budget-spent,"未报价项",unknown)
    if not totals:
        print("空表，未核算")
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=("shortlist","cost"))
    p.add_argument("file",type=Path)
    args=p.parse_args()
    try:
        (cost if args.mode=='cost' else shortlist)(args.file)
    except (OSError,ValueError,InvalidOperation,csv.Error) as exc:
        p.exit(2,f"无法处理，请核对模板和数值。{exc}\n")
