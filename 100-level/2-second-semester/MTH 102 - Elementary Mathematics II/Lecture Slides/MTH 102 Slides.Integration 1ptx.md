# MTH 102 Slides.Integration 1ptx

> Source: `MTH 102 Slides.Integration 1ptx.pptx` · 35 pages · text 35 · OCR 0


## Page 1

PAMO UNIVERSITY OF MEDICAL SCIENCES, PORT HARCOURT
Course Code: MTH 102
Course Title: Elementary Mathematics ll
Units: 3
SEMESTER: Second Semester
SESSION: 2025/2026 Academic Session
LECTURE PERIODS: MON. 3-5PM; TUES. 9AM-12 NOON LECTURE VENUE:SIR SIMINALAYE LECTURE THEATRE
LECTURER: Dr. Zuonaki Ongodiebi
Contacts: +2348032555521, ozuonaki@pums.edu.ng, zuonaki@ndu.edu.ng or zuonaki2bribai@gmail.com

## Page 2

COURSE OUTLINE
Functions
Limits and continuity
Derivative of functions (Differentiation)
Applications: relative minima and maxima, coordinate geometry, mechanics etc.
Integration (Anti-derivative or inverse of differentiation)
Applications: Area under a curve, volume of solid of revolution and mechanics.

## Page 3

Text Books
Introductory University Mathematics ll: Calculus. Edited by J. C. Amazigo.
Engineering Mathematics by K. A. Stroud
Relevant online materials

## Page 4

INTEGRATION
Definition: Integration is the reverse
process of differentiation (often referred
to as anti-derivative). Integration of a
function with respect to x is
denoted by . The symbol is
known as the integral symbol.

## Page 5

Having said that integration reverses the process of differentiation, it implies that since
\[
\frac{d}{dx}(\sin x)=\cos x\quad\Rightarrow\quad\int\cos x\,dx=\sin x,
\]
\[
\frac{d}{dx}(x^3)=3x^2\quad\Rightarrow\quad\int3x^2\,dx=x^3.
\]

## Page 6

\[
\frac{d}{dx}(x^3+5)=3x^2\quad\Rightarrow\quad\int3x^2\,dx=x^3+5,
\]
\[
\frac{d}{dx}(x^3-5)=3x^2\quad\Rightarrow\quad\int3x^2\,dx=x^3-5.
\]

Now suppose we are unaware of +5 in the 1st integral and -5 in the 2nd integral; it would have been impossible to know the exact results of the integral. As a result,

## Page 7

We are required to add an arbitrary constant ‘c’ whenever we integrate any function. That is,
\[
\int\cos x\,dx=\sin x+c,
\qquad
\int3x^2\,dx=x^3+c,
\]
where c is an arbitrary constant of integration.

## Page 8

Now if
\[
y=\frac{x^{n+1}}{n+1},\qquad \frac{dy}{dx}=x^n,
\]
then
\[
\int x^n\,dx=\frac{x^{n+1}}{n+1}+c
\quad\text{(This is a fundamental result).}
\]

Lets enumerate some standard integral results.

## Page 9

**Standard Integral Results:**

(i) \(\displaystyle\int x^n\,dx=\frac{x^{n+1}}{n+1}+c\)

(ii) \(\displaystyle\int\cos x\,dx=\sin x+c\)

(iii) \(\displaystyle\int\sin x\,dx=-\cos x+c\)

(iv) \(\displaystyle\int\sec^2x\,dx=\tan x+c\)

(v) \(\displaystyle\int\sec x\tan x\,dx=\sec x+c\)

(vi) \(\displaystyle\int e^x\,dx=e^x+c\)

## Page 10

(vii) \(\displaystyle\int\frac1x\,dx=\ln x+c\)

(viii) \(\displaystyle\int\frac1{1+x^2}\,dx=\tan^{-1}x+c\)

(ix) \(\displaystyle\int\frac1{\sqrt{1-x^2}}\,dx=\sin^{-1}x+c\)

(x) \(\displaystyle\int\frac{-1}{\sqrt{1-x^2}}\,dx=\cos^{-1}x+c\)

(xi) \(\displaystyle\int\frac1{\sqrt{1+x^2}}\,dx=\sinh^{-1}x+c\)

(xii) \(\displaystyle\int\frac1{\sqrt{x^2-1}}\,dx=\cosh^{-1}x+c\)

(xiii) \(\displaystyle\int\frac1{1-x^2}\,dx=\tanh^{-1}x+c\)

## Page 11

**Example 36: (A) Standard Integral Form**

Integrate the following:

(i) \(\displaystyle\int(x^3+2x+4)\,dx\)

(ii) \(\displaystyle\int\left(\frac{10}{x}+\sin x+e^x\right)\,dx\)

(iii) \(\displaystyle\int(x-1)(x+4)\,dx\)

(iv) \(\displaystyle\int\sqrt{x}\,dx\)

(v) \(\displaystyle\int\sqrt[3]{x^4}\,dx\)

## Page 12

**Solution:**

(i)
\[
\int(x^3+2x+4)\,dx=\frac{x^4}{4}+\frac{2x^2}{2}+4x+c
=\frac{x^4}{4}+x^2+4x+c.
\]

(ii)
\[
\int\left(\frac{10}{x}+\sin x+e^x\right)dx
=10\ln x-\cos x+e^x+c.
\]

(iii)
\[
\int(x-1)(x+4)\,dx=\int(x^2+3x-4)\,dx
=\frac{x^3}{3}+\frac{3x^2}{2}-4x+c.
\]

## Page 13

(iv)
\[
\int\sqrt{x}\,dx=\int x^{1/2}dx
=\frac{x^{1/2+1}}{1/2+1}+c
=\frac{x^{3/2}}{3/2}+c
=\frac{2x^{3/2}}3+c.
\]

(v)
\[
\int\sqrt[3]{x^4}\,dx=\int x^{4/3}dx
=\frac{x^{4/3+1}}{4/3+1}+c
=\frac{x^{7/3}}{7/3}+c
=\frac{3x^{7/3}}7+c.
\]

## Page 14

**Example 37: (B) Integral of the form**
\[
\int f(ax+b)\,dx;\quad\text{let }u=ax+b.
\]

Integrate the following:

(i) \(\displaystyle\int(3x+7)^6\,dx\)

(ii) \(\displaystyle\int\cos7x\,dx\)

(iii) \(\displaystyle\int\sin10x\,dx\)

(iv) \(\displaystyle\int\cosh26x\,dx\)

(v) \(\displaystyle\int\sinh\left(\frac13x\right)dx\)

(vi) \(\displaystyle\int e^{2x+1}\,dx\)

## Page 15

(i) \(\displaystyle\int(3x+7)^6dx\); let \(u=3x+7\), \(\dfrac{du}{dx}=3\).

\[
\Rightarrow du=3dx\quad\therefore dx=\frac{du}{3}.
\]

Now
\[
\int(3x+7)^6dx=\int u^6\frac{du}{3}
=\frac13\int u^6du=\frac13\cdot\frac{u^7}{7}+c
=\frac{u^7}{21}+c.
\]

Therefore,
\[
\int(3x+7)^6dx=\frac{(3x+7)^7}{21}+c.
\]

## Page 16

(ii) \(\displaystyle\int\cos7x\,dx\); let \(u=7x\), \(\dfrac{du}{dx}=7\).

\[
\Rightarrow du=7dx\quad\therefore dx=\frac{du}{7}.
\]

Now
\[
\int\cos7x\,dx=\int\cos u\frac{du}{7}
=\frac17\int\cos u\,du
=\frac17\sin u+c
=\frac17\sin7x+c.
\]

Therefore, \(\displaystyle\int\cos7x\,dx=\frac17\sin7x+c\).

## Page 17

Similarly,

(iii) \(\displaystyle\int\sin10x\,dx=-\frac1{10}\cos10x+c\)

(iv) \(\displaystyle\int\cosh26x\,dx=\frac1{26}\sinh26x+c\)

(v) \(\displaystyle\int\sinh\left(\frac13x\right)dx=3\cosh\left(\frac13x\right)+c\)

## Page 18

(iv) [label as printed] \(\displaystyle\int e^{2x+1}dx\); let \(u=2x+1\), \(\dfrac{du}{dx}=2\).

\[
\Rightarrow du=2dx\quad\therefore dx=\frac{du}{2}.
\]

Now
\[
\int e^{2x+1}dx=\int e^u\frac{du}{2}
=\frac12\int e^u du=\frac12e^u+c
=\frac12e^{2x+1}+c.
\]

Therefore, \(\displaystyle\int e^{2x+1}dx=\frac12e^{2x+1}+c\).

## Page 19

**Example 38: (C) Integral of the form**
\[
\int\frac{f'(x)}{f(x)}dx=\ln f(x)+c.
\]

**Recall:** \(\displaystyle\int\frac1x dx=\ln x+c\).

Integrate the following:

(i) \(\displaystyle\int\frac{2x}{x^2+5}\,dx\)

(ii) \(\displaystyle\int\frac{3x^2+4x}{x^3+2x^2-10}\,dx\)

(iii) \(\displaystyle\int\frac5x\,dx\)

(iv) \(\displaystyle\int\tan x\,dx\)

(v) \(\displaystyle\int\cot x\,dx\)

## Page 20

(i)
\[
\int\frac{2x}{x^2+5}\,dx=\ln(x^2+5)+c.
\]

(ii)
\[
\int\frac{3x^2+4x}{x^3+2x^2-10}\,dx
=\ln(x^3+2x^2-10)+c.
\]

(iii)
\[
\int\frac5x\,dx=5\int\frac1x\,dx=5\ln x+c.
\]

(iv)
\[
\int\tan x\,dx=\int\frac{\sin x}{\cos x}dx
=-\int\frac{-\sin x}{\cos x}dx=-\ln\cos x+c.
\]

(v)
\[
\int\cot x\,dx=\int\frac{\cos x}{\sin x}dx=\ln\sin x+c.
\]

## Page 21

**Example 39: (D) Integration by Partial Fraction**

Integrate the following:

(i) \(\displaystyle\int\frac{2}{x^2-4}\,dx\)

(ii) \(\displaystyle\int\frac{x-7}{x^2-x-2}\,dx\)

(iii) \(\displaystyle\int\frac{2x-4}{(x-5)^2}\,dx\)

## Page 22

\[
\int\frac{2}{x^2-4}\,dx,\quad\text{but}\quad
\frac2{x^2-4}=\frac2{(x-2)(x+2)}
=\frac A{x-2}+\frac B{x+2}.
\]

\[
\frac{A(x+2)+B(x-2)}{(x-2)(x+2)}=\frac2{x^2-4}
\quad\Rightarrow\quad A(x+2)+B(x-2)=2.
\]

Therefore, \(A=\frac12\), \(B=-\frac12\).

## Page 23

\[
\int\frac2{x^2-4}\,dx
=\int\left(\frac{1/2}{x-2}-\frac{1/2}{x+2}\right)dx
=\frac12\int\left(\frac1{x-2}-\frac1{x+2}\right)dx
\]
\[
=\frac12\{\ln(x-2)-\ln(x+2)\}+c
=\frac12\ln\frac{x-2}{x+2}+c.
\]

(ii)
\[
\int\frac{x-7}{x^2-x-2}\,dx
=\int\frac{x-7}{(x+1)(x-2)}\,dx
=\int\left(\frac{8/3}{x+1}-\frac{5/3}{x-2}\right)dx
\]
\[
=\frac83\int\frac1{x+1}\,dx-\frac53\int\frac1{x-2}\,dx
=\frac83\ln(x+1)-\frac53\ln(x-2)+c.
\]

## Page 24

(iii)
\[
\int\frac{2x-4}{(x-5)^2}\,dx,
\quad\text{but}\quad
\frac A{x-5}+\frac B{(x-5)^2}
=\frac2{x-5}+\frac6{(x-5)^2}.
\]

Therefore,
\[
\int\frac{2x-4}{(x-5)^2}\,dx
=\int\left(\frac2{x-5}+\frac6{(x-5)^2}\right)dx
=\int\frac2{x-5}\,dx+\int\frac6{(x-5)^2}\,dx.
\]

## Page 25

For \(\displaystyle\int\frac6{(x-5)^2}dx\), let \(u=x-5\), \(du=dx\).

\[
\int\frac6{(x-5)^2}dx
=6\int\frac1{u^2}du
=6\int u^{-2}du
=6\left(\frac{u^{-1}}{-1}\right)+c
=-\frac6u+c
=-\frac6{x-5}+c.
\]

Therefore,
\[
\int\frac2{x-5}dx+\int\frac6{(x-5)^2}dx
=2\ln(x-5)-\frac6{x-5}+c.
\]

## Page 26

(13) \(\displaystyle\int e^{5x}dx\)

(a) \(e^{5x}+c\) (b) \(5e^{5x}+c\) (c) \(\dfrac{e^{5x}}5+c\) (d) \(-\dfrac{e^{5x}}5+c\)

(14) \(\displaystyle\int\sec^2 35x\,dx\)

(a) \(\tan35x+c\) (b) \(\cos35x+c\) (c) \(\dfrac1{35}\sec35x+c\) (d) \(\dfrac1{35}\tan35x+c\)

(15) \(\displaystyle\int\frac6{(x-2)(x+1)}dx\)

(a) \(\ln\dfrac{x-2}{x+1}+c\)

(b) \(2\ln\dfrac{x+1}{x-2}+c\)

(c) \(2\ln\dfrac{x-2}{x+1}+c\)

(d) \(\dfrac16\ln\dfrac{x-2}{x+1}+c\)

## Page 27

**Example 40: (E) Integration by appropriate algebraic substitution**

Integrate the following:

(i) \(\displaystyle\int xe^{x^2}dx\)

(ii) \(\displaystyle\int x^2\sin x^3\,dx\)

(iii) \(\displaystyle\int x^2\sqrt{4+x^3}\,dx\)

## Page 28

(i) \(\displaystyle\int xe^{x^2}dx\); let \(u=x^2\); \(\dfrac{du}{dx}=2x\), so \(\dfrac{du}{2}=x\,dx\).

\[
\int xe^{x^2}dx=\int e^u\frac{du}{2}
=\frac12\int e^u du=\frac{e^u}{2}+c.
\]

Therefore,
\[
\int xe^{x^2}dx=\frac{e^{x^2}}2+c.
\]

## Page 29

(ii) \(\displaystyle\int x^2\sin x^3dx\); let \(u=x^3\); \(\dfrac{du}{dx}=3x^2\), so \(\dfrac{du}{3}=x^2dx\).

\[
\int x^2\sin x^3dx=\int\sin u\frac{du}{3}
=\frac13\int\sin u\,du=-\frac{\cos u}{3}+c.
\]

Therefore,
\[
\int x^2\sin x^3dx=-\frac{\cos x^3}{3}+c.
\]

## Page 30

(iii) \(\displaystyle\int x^2\sqrt{4+x^3}dx\); let \(u=4+x^3\); \(\dfrac{du}{dx}=3x^2\), so \(\dfrac{du}{3}=x^2dx\).

\[
\int x^2\sqrt{4+x^3}dx
=\int\sqrt{u}\frac{du}{3}
=\frac13\int\sqrt{u}\,du
=\frac13\left(\frac{2u^{3/2}}3\right)+c
=\frac{2u^{3/2}}9+c.
\]

Therefore,
\[
\int x^2\sqrt{4+x^3}dx=\frac{2(4+x^3)^{3/2}}9+c.
\]

## Page 31

**Example 41: (F) Integral of the form**
\[
\int a^x dx=\frac{a^x}{\ln a}+c.
\]

Recall if \(y=a^x\), then \(\dfrac{dy}{dx}=a^x\ln a\).

If \(y=\dfrac{a^x}{\ln a}\),
\[
\frac{dy}{dx}=\frac{d}{dx}\left(\frac{a^x}{\ln a}\right)
=\frac1{\ln a}\frac{d}{dx}a^x
=\frac{a^x\ln a}{\ln a}=a^x.
\]

Therefore,
\[
\int a^x dx=\frac{a^x}{\ln a}+c.
\]

## Page 32

Integrate the following:

(i) \(\displaystyle\int5^x dx\)

(ii) \(\displaystyle\int25^x dx\)

(iii) \(\displaystyle\int9^{5x}dx\)

**Solution:**

(i) \(\displaystyle\int5^x dx=\frac{5^x}{\ln5}+c\)

(ii) \(\displaystyle\int25^x dx=\frac{25^x}{\ln25}+c\)

## Page 33

(iii) \(\displaystyle\int9^{5x}dx\); let \(u=5x\), \(\dfrac{du}{dx}=5\), so \(dx=\dfrac{du}{5}\).

\[
\int9^{5x}dx=\int9^u\frac{du}{5}
=\frac15\int9^u du
=\frac15\left(\frac{9^u}{\ln9}\right)+c.
\]

Therefore,
\[
\int9^{5x}dx=\frac{9^{5x}}{5\ln9}+c.
\]

## Page 34

(16) Integrate \(\displaystyle\int10^{3x}dx\).

(a) \(\dfrac{3^{10x}}{10\ln3}+c\) (b) \(\dfrac{10^{3x}}{\ln10}+c\) (c) \(\dfrac{10^{3x}}{3\ln10}+c\) (d) \(\dfrac{3^{10x}}{10\ln10}+c\)

(17) Find the anti-derivative of \(\cos3x\).

(a) \(-3\sin3x\) (b) \(\dfrac{\sin3x}{3}+c\) (c) \(\dfrac{\sin3x}{2}\) (d) \(-\dfrac{\sin3x}{3}+c\)

(18) Evaluate \(\displaystyle\int2xe^{x^2}dx\).

(a) \(\dfrac{e^{x^2}}4+c\) (b) \(\dfrac{xe^{x^2}}4+c\) (c) \(\dfrac{e^{x^3}}3+c\) (d) \(e^{x^2}+c\)

## Page 35

**Example 42: (E) Integration by Parts**

Recall: if \(y=uv\),
\[
\frac{dy}{dx}=u\frac{dv}{dx}+v\frac{du}{dx}.
\]

\[
\Rightarrow\int\frac{dy}{dx}dx
=\int u\frac{dv}{dx}dx+\int v\frac{du}{dx}dx
\Rightarrow\int dy=\int u\,dv+\int v\,du
\Rightarrow uv=\int u\,dv+\int v\,du.
\]

Therefore,
\[
\int u\,dv=uv-\int v\,du
\quad\text{or}\quad
\int v\,du=uv-\int u\,dv.
\]

## MTH 102 — Integration (part 2)

