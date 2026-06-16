import numpy as np
from pysat.solvers import Cadical195
from pysat.formula import IDPool, CNF
from sat_基本操作 import *
from 基本操作杂 import *
'''
acorn算法的状态到状态的线性链
'''
#参数区
len_st=293


def acornxor(m,vp,mask,p1,p2,p3):

    new_p2 = vp.id()
    new_p3 = vp.id()
    xor(m,[mask[p2],mask[p1],new_p2],0)
    xor(m,[mask[p3],mask[p1],new_p3],0)
    mask[p2]=new_p2
    mask[p3]=new_p3
    return  mask


def maj(m,vp,mask,outmask,p1,p2,p3):
    inmask1=vp.id()
    inmask2=vp.id()
    inmask3=vp.id()
    newmask1=vp.id()
    newmask2=vp.id()
    newmask3=vp.id()
    #输出为0，输入为0
    m.add_clause([outmask,-inmask1])
    m.add_clause([outmask,-inmask2])
    m.add_clause([outmask,-inmask3])
    #输出为1 排除输入2个1或全0
    m.add_clause([-outmask,-inmask1,-inmask2,inmask3])
    m.add_clause([-outmask, -inmask1, inmask2, -inmask3])
    m.add_clause([-outmask, inmask1, -inmask2, -inmask3])
    m.add_clause([-outmask, inmask1, inmask2, inmask3])
    xor(m,[inmask1,newmask1,mask[p1]],0)
    xor(m,[inmask2,newmask2,mask[p2]],0)
    xor(m,[inmask3,newmask3,mask[p3]],0)
    mask[p1]=newmask1
    mask[p2]=newmask2
    mask[p3]=newmask3
    return mask


def ch(m,vp,mask,outmask,p1,p2,p3):
    inmask1=vp.id()
    inmask2=vp.id()
    inmask3=vp.id()
    newmask1=vp.id()
    newmask2=vp.id()
    newmask3=vp.id()
    #输出为0，输入为0
    m.add_clause([outmask,-inmask1])
    m.add_clause([outmask,-inmask2])
    m.add_clause([outmask,-inmask3])
    #输出为1 排除输入3个1  全0  只有1  2+3
    m.add_clause([-outmask,-inmask1,-inmask2,-inmask3])
    m.add_clause([-outmask, inmask1, inmask2, inmask3])
    m.add_clause([-outmask, -inmask1, inmask2, inmask3])
    m.add_clause([-outmask, inmask1, -inmask2, -inmask3])
    xor(m,[inmask1,newmask1,mask[p1]],0)
    xor(m,[inmask2,newmask2,mask[p2]],0)
    xor(m,[inmask3,newmask3,mask[p3]],0)
    mask[p1]=newmask1
    mask[p2]=newmask2
    mask[p3]=newmask3
    return mask

def fbk(m, vp, mask,ca,cb,list_wt):
    f=mask[0]

    new107 = vp.id()
    xor(m, [mask[107], new107, f], 0)
    mask[107] = new107


    #先确定固定部分
    list_wt.append(f)
    mask=maj(m,vp,mask,f,244,23,160)
    #确定ca部分
    if ca:
        new196=vp.id()
        xor(m,[mask[196],new196,f],0)
        mask[196]=new196
    #确定cb部分
    if cb:
        new12 = vp.id()
        xor(m, [mask[12], new12, f], 0)
        mask[12] = new12

        new154 = vp.id()
        xor(m, [mask[154], new154, f], 0)
        mask[154] = new154

        # list_wt.append(f)
        # list_wt.append(f)
        mask = maj(m, vp, mask, f, 235, 61, 193)
        mask = ch(m, vp, mask, f, 230, 111, 66)

    # 把f赋值到mask

    for i in range(len_st-1):
        mask[i]=mask[i+1]
    mask[len_st-1]=f

    return mask
def oner(m,vp,mask,ca,cb,list_wt):
    mask=acornxor(m,vp,mask,289,235,230)
    mask=acornxor(m, vp, mask, 230,196,193)
    mask=acornxor(m, vp, mask,193,160,154)
    mask=acornxor(m, vp, mask, 154,111,107)
    mask=acornxor(m, vp, mask, 107,66,61)
    mask=acornxor(m, vp, mask, 61, 23,0)
    #先生成fbk
    mask=fbk(m, vp, mask,ca,cb,list_wt)

    return mask

def tes(rd,ca,cb,k):
    m=Cadical195()
    vp=IDPool()
    #创建初始变量
    mask=[vp.id() for i in range(len_st)]
    list_mask=[]
    list_wt=[]
    list_mask.append(mask.copy())

    #轮函数运行
    for i in range(rd):
        mask=oner(m,vp,mask,ca,cb,list_wt)
        list_mask.append(mask.copy())

    #约束输出mask
    m.add_clause(mask)
    #约束线性相关性
    jia_le_eq(m,list_wt, k,vp)

    #求解输出
    sat = m.solve()
    if sat:
        res=m.get_model()
        print('inmask=[',end='')
        for i in range(len_st):
            a=get_value(res,list_mask[0][i])
            print(a,end=',')
        print(']')
        print('outmask=[',end='')
        for i in range(len_st):
            a = get_value(res, list_mask[-1][i])
            print(a, end=',')
        print(']')
        jishu=0
        for i in list_wt:
            jishu+=get_value(res,i)
        print('wt=',jishu)
        #输出16进制的掩码
        jishu=0
        for i in range(len_st):
            a=get_value(res,list_mask[0][i])
            jishu+=a<<i
        print('0x%074x'%jishu)
        jishu = 0
        for i in range(len_st):
            a = get_value(res, list_mask[-1][i])
            jishu += a << i
        print('0x%074x' % jishu)
# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    rd=256
    ca,cb,k=1,1,1
    print('rd=', rd)
    print('ca=', ca)
    print('cb=', cb)
    tes(rd,ca,cb,k)

