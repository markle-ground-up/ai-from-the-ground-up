## @file check_calculations.py
# @brief AI from the Ground Up - Shared project resource.
# @author Brian A. Markle
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md; no license grant.

"""Independent first-pass arithmetic checks for selected examples in chapters 15–48.
Standard-library only. Not a complete mathematical proof, model test or hardware benchmark.
"""
import math
checks=[]
def check(label,got,expected,tol=1e-9):
    assert math.isclose(got,expected,abs_tol=tol,rel_tol=tol),(label,got,expected)
    checks.append(label)
    print(f"PASS {label}: {got:.8g} (expected {expected:g})")
# selected published numerical examples
g=lambda *counts:1-sum((k/sum(counts))**2 for k in counts)
check('Ch15 Gini parent',g(4,4),.5)
check('Ch15 weighted impurity reduction',g(4,4)-(5/8*g(4,1)+3/8*g(3,0)),.3)
check('Ch15 digit accuracy',349/360,.9694,5e-5)
check('Ch16 signed distance',(3*2+4*3-10)/math.hypot(3,4),1.6)
check('Ch16 RBF',math.exp(-4),.0183,5e-5)
check('Ch16 naive Bayes',(.6*.8*.5)/(.6*.8*.5+.4*.3*.7),.741,5e-4)
check('Ch17 balanced accuracy',(.7+.925)/2,.8125)
check('Ch17 MCC',(14*74-6*6)/math.sqrt(20*20*80*80),.625)
check('Ch17 class A F1',30/37,.8108,5e-5)
check('Ch18 leaked mean',16/3,5.33,.004)
check('Ch18 candidate count',3+3*3,12)
check('Ch19 initial inertia',0+4+0+4,8)
check('Ch19 silhouette',(5-2)/5,.6)
check('Ch20 mean linkage',sum([5,8,4,7])/4,6)
check('Ch20 Ward increase',2*2/(2+2)*(6.5-.5)**2,36)
check('Ch21 PCA principal eigenvalue',1+4,5)
check('Ch21 projection',(1+4)/math.sqrt(5),math.sqrt(5))
check('Ch22 Mahalanobis squared',(2-1.8)/.19,1.05,.004)
check('Ch22 LOF',((2/3+1/2)/2)/(2/13),91/24)
check('Ch23 neuron',2*.5+3*(-.2)+.1,.5)
check('Ch24 output probability',1/(1+math.exp(-2*math.tanh(1))),.8210,5e-5)
check('Ch24 loss one',-math.log(.8),.2231,5e-5)
check('Ch25 parameter count',64*32+32+32*10+10,2410)
check('Ch25 reported speedup',182.4506/72.3854,2.52,.003)
check('Ch26 convolution parameter count',8*(1*3*3+1),80)
check('Ch26 convolution activations',6*6*8,288)
check('Ch27 recurrent state',math.tanh(.5*math.tanh(1)),.3634,5e-5)
check('Ch28 discounted return',-.04-.038+.9025,.8245)
check('Ch28 Q update',.2+.2*(-.04+.95*.6-.2),.266)
check('Ch29 cosine',4/5,.8)
check('Ch30 first weight',math.exp(1/math.sqrt(2))/(2*math.exp(1/math.sqrt(2))+1),.4011,5e-5)
check('Ch30 position encoding',math.sin(.01),.01,5e-5)
check('Ch31 negative log likelihood',sum([-math.log(.5),-math.log(.25),-math.log(.5)])/3,.9242,5e-5)
check('Ch32 latent MSE',((2-3)**2+(4-3)**2)/2,1)
check('Ch32 forward noising',math.sqrt(.64)*2+math.sqrt(1-.64)*(-1),1)
check('Ch33 cosine',3/math.sqrt(15),.774597,5e-6)
check('Ch34 planner score',math.log(.25)+2*math.log(2/73),-8.581,.0001)
check('Ch35 sample mean',(20+21+23)/3,21.3333,5e-5)
check('Ch36 data volume',10*20*16*3600,11520000)
check('Ch36 reduction',1-1440000/11520000,.875)
check('Ch37 fixed point',8*12+4*(-4)-32,48)
check('Ch38 linear score',.2*20+.5*2-6,-1)
check('Ch41 threshold cost',3+3*1,6)
check('Ch42 review coverage',5/8,.625)
check('Ch47 coverage',5/6,.8333,5e-5)
# additional teaching scenarios written for the fourth draft
check('Ch34 illustrative speedup',.50/.30,5/3)
check('Ch35 unique coverage',6/8,.75)
check('Ch36 timely fraction',92/100,.92)
check('Ch37 queue fill estimate',4/(10-5),.8)
check('Ch38 contract agreement',7/8,.875)
check('Ch39 minimum payload reduction',600*12,7200)
check('Ch40 priority',3*3,9)
check('Ch41 rare-event precision',9/108,1/12)
check('Ch42 decided-only accuracy',13/14,.928571,1e-6)
check('Ch43 case agreement',9/10,.9)
check('Ch44 planned check pass fraction',10/12,5/6)
check('Ch45 validation mean',sum([.82,.78,.80,.84])/4,.81)
check('Ch46 expected behavior agreement',8/10,.8)
check('Ch47 minimum payload',512+128+1024,1664)
check('Ch48 case agreement',11/12,.916667,1e-6)
check('Appendix A RMSE',math.sqrt(14/3),2.160,5e-4)
check('Appendix A F1',16/22,.7273,5e-5)
print(f'PASS: {len(checks)} selected arithmetic checks; not complete mathematical or runtime validation.')
