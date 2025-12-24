from fractions import Fraction
import numpy as np

def FracArray( m ):
    Array = np.array( m, dtype = object )
    return np.vectorize( Fraction )( Array )

"""
三个逻辑大师坐在一起，每人额头上写着一个自然数。三人都看不到自己的数，已知其中一个数等于另外两个数的和。主持人问甲：你知道自己的数是什么吗？甲说不知道。再问乙，乙也不知道。再问丙，丙也不知道。第二轮再问甲，甲还是不知道。再问乙，不知道。再问丙，丙说：我的数是 144。那么甲和乙的数是多少？

用三元组 x, y, z 表示三个未知数 a, b, c 的关系为 ax + by + cz = 0。
Rules 的三项初始等式表示 a, b, c != 0。每一次问答，回答者若发现当自己为另外两数之差则与前面的不等式矛盾，即可推知自己的数。每一次回答不知道，说明 Rules 中的关系都是不等式，且由此推理出的新关系也为不等式。将新的不等式也加入 Rules。直到回答知道时，说明这一步新推理出的关系中有一项为等式。
Steps 是每个人回答时透露出的条件，即自己的数是否可能为另外两数的差。若不可能为差，就能获知自己的数。
"""
Rules = [FracArray( [1, 0, 0] ), FracArray( [0, 1, 0] ), FracArray( [0, 0, 1] )]

Steps = [[FracArray( [1, 1, -1] ), FracArray( [-1, 1, -1] )],
        [FracArray( [1, 1, -1] ), FracArray( [1, -1, -1] )],
        [FracArray( [1, -1, -1] ), FracArray( [1, -1, 1] )]]
        
def Solve( m0, m1, pos ):
    assert m1[pos] != 0
    return m0 - ( m0[pos] / m1[pos] ) * m1

def IsSame( a0, a1 ):
    if a0.shape != a1.shape:
        return False
    a0, a1 = a0.flatten(), a1.flatten()
    for i, x in enumerate( a0 ):
        if x != 0:
            a0 *= ( a1[i] / x )
            return np.array_equal( a0, a1 )
    return True
    
for j in range( 6 ):
    RulesNum = len( Rules )
    print( 'Round', j )
    j %= 3
    for r in Rules[:]:
        for i in ( 0, 1 ):
            NewRule = Solve( r, Steps[j][i], j )
            if np.prod( NewRule[NewRule != 0] ) < 0 and not any( [IsSame( NewRule, ExitRule ) for ExitRule in Rules] ):
                Rules.append( NewRule )
                print( 'add', r, '=>', NewRule )

SUM = 120
ChkRules = Rules[:RulesNum]

for r in Rules[RulesNum:]:
    r = r[:2]
    assert all( [ri != 0 and ri.denominator == 1 for ri in r] )
    r = [abs( ri.numerator ) for ri in r]
    print( r[0],'a ==', r[1], 'b' )
    if SUM % ( r[0] + r[1] ) == 0:
        u = SUM / ( r[0] + r[1] )
        for r0 in ChkRules:
            if ( r0[0] + r[0], r0[1] + r[1] ) == ( 0, 0 ) or ( r0[0] - r[0], r0[1] - r[1] ) == ( 0, 0 ): 
            # if r0[0] * u * r[0] + r0[1] * u * r[1] + r0[2] * SUM == 0:
                print( r0, '-- no' )
                break
        else:
            print( 'result:', u * r[1], u * r[0] )
    