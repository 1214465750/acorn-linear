import math

import cupy as np


def maj(a,b,c):
    return (a&b)^(a&c)^(c&b)
def ch(a,b,c):
    return (a&b)^((~a)&c)


def oneenc(state,ca,cb,m):

    state[:,289] = state[:,289] ^ state[:,235] ^ state[:,230]
    state[:,230] = state[:,230] ^ state[:,196] ^ state[:,193]
    state[:,193] = state[:,193] ^ state[:,160] ^ state[:,154]
    state[:,154] = state[:,154] ^ state[:,111] ^ state[:,107]
    state[:,107] = state[:,107] ^ state[:,66] ^ state[:,61]
    state[:,61] = state[:,61] ^ state[:,23] ^ state[:,0]
    #fbk
    f=~state[:,0]^state[:,107]^maj(state[:,244],state[:,23],state[:,160])
    if ca==1:
        f=f^state[:,196]
    if cb==1:
        f = f ^ state[:,12]^state[:,154]^maj(state[:,235],state[:,61],state[:,193])^ch(state[:,230],state[:,111],state[:,66])
    state[:,:292] = state[:,1:]
    state[:,292] = f
    return state
def tes(rd,inmask,outmask,ca,cb):
    num_data=2**20
    yici=2**20
    cishu=num_data//yici
    jishu=0
    inmask = np.array(inmask, dtype=np.bool_)
    outmask = np.array(outmask, dtype=np.bool_)
    m=np.random.choice([False, True], size=(rd))
    for i in range(cishu):
        state = np.random.choice([False, True], size=(yici, 293))
        inistate=state.copy()
        for j in range(rd):
            state=oneenc(state,ca,cb,m[j])
        arr=(inistate&inmask)^(state&outmask)
        row_xor = np.sum(arr, axis=1) % 2
        jishu+=np.sum(row_xor)
    cor=1-2*jishu/num_data
    if cor>0:
        print('+')
    else:
        print('-')
    cor=abs(cor)
    print(math.log2(cor))

if __name__ == '__main__':
    rd = 256
    ca = 1
    cb = 1
    inmask = [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
              1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1,
              1, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0,
              0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1,
              1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1,
              0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1,
              0, 1, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0,
              1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1,
              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, ]
    outmask = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
               0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
               0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
               0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
               0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
               0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
               0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
               0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
               0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, ]
    wt = 0

    tes(rd,inmask,outmask,ca,cb)