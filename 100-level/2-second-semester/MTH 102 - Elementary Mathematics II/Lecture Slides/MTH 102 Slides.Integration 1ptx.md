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

Having said that integration reverses the
process of differentiation, it implies that
since

## Page 6

.
Now suppose we are unaware of +5 in the 1st integral and -5 in the 2nd integral; it would have been impossible to know the exact results of the integral. As a result,

## Page 7

we are required to add an arbitrary
constant ‘c’ whenever we integrate any
function. That is,
where c is an arbitrary constant of
integration.

## Page 8

Now if
Lets enumerate some standard integral
results

## Page 9

Standard Integral Results:

## Page 10

.

## Page 11

Example 36: (A) Standard Integral Form
Integrate the following:

## Page 12

Solution:

## Page 13

.

## Page 14

Example 37: (B) Integral of the form
; let
Integrate the following:

## Page 15

Solution:

## Page 16

[image-only slide — 3 image(s), no extractable text]

## Page 17

similarly,

## Page 18

.

## Page 19

Example 38: (C) Integral of the form
Recall:
Integrate the following:

## Page 20

.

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

