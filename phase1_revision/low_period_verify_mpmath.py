#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
独立数值认证：§4 low_period_check 中内嵌 SageMath 脚本的 mpmath 等价实现。
用高精度数值根替代 QQbar/AA 精确代数数，逐项核对 q=3,4,5 的声称界。
结论如实打印；不修改任何论文文档。
"""
import sys
import mpmath as mp

mp.mp.dps = 90

def poly_F(q):
    """F_0=0, F_{j+1}=F_j^2+x 作为多项式（系数 list，低次在前）。"""
    f = [mp.mpf(0)]
    for _ in range(q):
        # f = f*f + x
        g = [mp.mpf(0)] * (2*len(f)-1)
        for i, a in enumerate(f):
            for j, b in enumerate(f):
                g[i+j] += a*b
        if len(g) < 2:
            g = g + [mp.mpf(0)]
        g[1] += mp.mpf(1)
        f = g
    return f

def poly_val(c, z):
    r = mp.mpf(0)
    for a in reversed(c):
        r = r*z + a
    return r

def roots_of(c, n=None):
    # c 低次在前；mpmath.polyroots 要求高次在前
    hi = list(reversed(c))
    while len(hi) > 1 and abs(hi[0]) < mp.mpf('1e-80'):
        hi = hi[1:]
    return mp.polyroots(hi, maxsteps=500, extraprec=200)

def edge3(A):
    """对每对根构造中垂线参数化，在 Voronoi 胞内最小化 P=∏D_z，返回 1/sqrt(min P)。"""
    T = [mp.mpf(0)]
    vals = []
    N = len(A)
    for j in range(N):
        for i in range(j):
            a, b = A[i], A[j]
            m = (a+b)/2
            v = mp.mpc(0, 1)*(b-a)
            # D_z(t) = (Re(m-z)+Re(v)t)^2 + (Im(m-z)+Im(v)t)^2
            # 展开为二次 at^2+bt+c（实系数）
            Ds = []
            for z in A:
                d = m - z
                aa = v.real**2 + v.imag**2
                bb = 2*(d.real*v.real + d.imag*v.imag)
                cc = d.real**2 + d.imag**2
                Ds.append((aa, bb, cc))
            # P = ∏_{k≠i} D_k, 用实系数多项式乘法
            P = [mp.mpf(1)]
            for k in range(N):
                if k == i:
                    continue
                aa, bb, cc = Ds[k]
                new = [mp.mpf(0)]*(len(P)+2)
                for p, cp in enumerate(P):
                    new[p]   += cp*cc
                    new[p+1] += cp*bb
                    new[p+2] += cp*aa
                P = new
            # P'(t) 的实根
            dP = [P[k+1]*(k+1) for k in range(len(P)-1)]
            cand = []
            if len(dP) >= 1 and any(abs(x) > mp.mpf('1e-60') for x in dP):
                for u in roots_of(dP, len(dP)-1):
                    if abs(mp.im(u)) < mp.mpf('1e-40'):
                        cand.append(mp.re(u))
            # h - D_i 的实根（端点）
            ai, bi, ci = Ds[i]
            for k in range(N):
                ak, bk, ck = Ds[k]
                # (ak-ai)t^2+(bk-bi)t+(ck-ci)=0
                ca, cb, cc2 = ak-ai, bk-bi, ck-ci
                if abs(ca) < mp.mpf('1e-50'):
                    if abs(cb) > mp.mpf('1e-50'):
                        cand.append(-cc2/cb)
                    continue
                disc = cb*cb - 4*ca*cc2
                if disc < 0:
                    continue
                sd = mp.sqrt(disc)
                cand.append((-cb+sd)/(2*ca))
                cand.append((-cb-sd)/(2*ca))
            for u in cand:
                # 可行性：D_i(u) <= D_z(u) for all z
                di = ai*u*u + bi*u + ci
                if all(di <= (Ds[k][0]*u*u + Ds[k][1]*u + Ds[k][2]) + mp.mpf('1e-40')
                       for k in range(N)):
                    pv = mp.mpf(0)
                    for cp in reversed(P):
                        pv = pv*u + cp
                    if pv > 0:
                        vals.append(pv)
    if not vals:
        return None
    return 1/mp.sqrt(min(vals))

def run():
    print("精度 dps =", mp.mp.dps)
    for q in (3, 4, 5):
        c = poly_F(q)
        deg = len(c)-1
        A = roots_of(c, deg)
        print(f"\n===== q={q}: deg(F_q)={deg}, roots={len(A)} =====")
        if q == 3:
            K = edge3(A)
            print("C_3* (数值) =", mp.nstr(K, 30))
            ok_interval = mp.mpf('1.42') < K < mp.mpf('1.43')
            print("断言 1.42 < C_3* < 1.43 :", "PASS" if ok_interval else "FAIL")
            # 根对中点商 < 7/5
            worst = mp.mpf(0)
            for j in range(len(A)):
                for i in range(j):
                    m = (A[i]+A[j])/2
                    fm = abs(poly_val(c, m))
                    if fm == 0:
                        print("  中点即根，跳过")
                        continue
                    mind = min(abs(m-z) for z in A)
                    worst = max(worst, mind/fm)
            print("max over pairs of (min|m-z|/|F_3(m)|) =", mp.nstr(worst, 30))
            print("断言 根对中点商 < 7/5=1.4 :", "PASS" if worst < mp.mpf('1.4') else "FAIL")
        else:
            mind = min(abs(z + mp.mpf('0.5')) for z in A)
            print("min|z+1/2| =", mp.nstr(mind, 30))
            # min|z+1/2| = 1/2 需要精确相等；数值检验是否≥1/2 且接近
            print("断言 min|z+1/2| >= 1/2 :", "PASS" if mind >= mp.mpf('0.5')-mp.mpf('1e-25') else "FAIL")
            # d = F'_q
            dc = [c[k]*k for k in range(1, len(c))]
            S = mp.mpf(0)
            for z in A:
                dv = abs(poly_val(dc, z))
                S += mp.ceil(256/dv)/mp.mpf(256)
            bound = 4 if q == 4 else 6
            print("S_q (逐项向上取整上界) =", mp.nstr(S, 30))
            print(f"断言 S_q < {bound} :", "PASS" if S < bound else "FAIL")

if __name__ == "__main__":
    run()
