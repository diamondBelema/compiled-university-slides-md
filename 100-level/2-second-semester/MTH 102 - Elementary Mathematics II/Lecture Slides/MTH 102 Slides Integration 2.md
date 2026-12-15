# MTH 102 Slides Integration 2

> Source: `MTH 102 Slides Integration 2.pptx` · 27 pages · text 27 · OCR 0


## Page 1

PAMO UNIVERSITY OF MEDICAL SCIENCES, PORT HARCOURT
Course Code: MTH 102
Course Title: Elementary Mathematics ll
Units: 3
SEMESTER: Second Semester
SESSION: 2023/2024 Academic Session
LECTURE PERIODS: MON. 3-5PM; TUES. 9AM-12 NOON
LECTURE VENUE:FIRST YEAR LECTURE HALL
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

Integrate the following:

(i) \(\displaystyle\int xe^x dx\)

(ii) \(\displaystyle\int x^2e^x dx\)

(iii) \(\displaystyle\int x^2\cos x\,dx\)

(iv) \(\displaystyle\int x^2\sin x\,dx\)

**Solution (i) setup:** For \(\displaystyle\int xe^x dx\), identify \(u=x\) and \(dv=e^x dx\). Use \(\displaystyle\int u\,dv=uv-\int v\,du\).

## Page 5

Since \(u=x\), \(dv=e^x dx\), then \(v=e^x\) and \(du=dx\).

\[
\int xe^x dx=xe^x-\int e^x dx
=xe^x-e^x+c
=e^x(x-1)+c.
\]

## Page 6

(ii) \(\displaystyle\int x^2e^x dx\); let \(u=x^2\), \(dv=e^x dx\).

\[
du=2x\,dx,\qquad v=e^x.
\]

\[
\int x^2e^x dx=x^2e^x-\int2xe^x dx
=x^2e^x-2\int xe^x dx
=x^2e^x-2(xe^x-e^x)+c.
\]

Therefore,
\[
\int x^2e^x dx=x^2e^x-2(xe^x-e^x)+c.
\]

## Page 7

(iii) \(\displaystyle\int x^2\cos x\,dx\); let \(u=x^2\), \(dv=\cos x\,dx\).

\[
du=2x\,dx,\qquad v=\sin x.
\]

Therefore,
\[
\int x^2\cos x\,dx=x^2\sin x-\int2x\sin x\,dx
=x^2\sin x-2\int x\sin x\,dx.
\]

## Page 8

(iii) $\int x^2\cos x\,dx$  let $u =x^2$; $dv =\cos x\,dx$

$\Rightarrow du =2x\,dx$; $v =\sin x$

$\therefore \int u\,dv =uv - \int v\,du$ becomes

$\int x^2\cos x\,dx =x^2\sin x - \int 2x\sin x\,dx$

$=x^2\sin x - 2\int x\sin x\,dx$

## Page 9

Now for \(\displaystyle\int x\sin x\,dx\), let \(u=x\), \(dv=\sin x\,dx\). Then \(du=dx\), \(v=-\cos x\).

\[
\int x\sin x\,dx=-x\cos x-\int(-\cos x)dx
=-x\cos x+\sin x+c.
\]

Therefore,
\[
\int x^2\cos x\,dx=x^2\sin x-2(-x\cos x+\sin x)+c
=x^2\sin x+2x\cos x-2\sin x+c.
\]

## Page 10

(iv) \(\displaystyle\int x^2\sin x\,dx\); let \(u=x^2\), \(dv=\sin x\,dx\).

\[
du=2x\,dx,\qquad v=-\cos x.
\]

\[
\int x^2\sin x\,dx=-x^2\cos x-\int(-2x\cos x)dx
=-x^2\cos x+2\int x\cos x\,dx.
\]

## Page 11

Now for \(\displaystyle\int x\cos x\,dx\), let \(u=x\), \(dv=\cos x\,dx\). Then \(du=dx\), \(v=\sin x\).

\[
\int x\cos x\,dx=x\sin x-\int\sin x\,dx
=x\sin x-(-\cos x)+c
=x\sin x+\cos x+c.
\]

Therefore,
\[
\int x^2\sin x\,dx=-x^2\cos x+2(x\sin x+\cos x)+c
=-x^2\cos x+2x\sin x+2\cos x+c.
\]

## Page 12

**Example 43: (F) Powers of Trigonometric Functions. Integrate the following:**

(i) \(\displaystyle\int\sin^2x\,dx\)

(ii) \(\displaystyle\int\cos^2x\,dx\)

(iii) \(\displaystyle\int\tan^2x\,dx\)

(iv) \(\displaystyle\int\sin^2x\cos x\,dx\)

(v) \(\displaystyle\int\cos^2x\sin x\,dx\)

(vi) \(\displaystyle\int\sin^3x\,dx\)

(vii) \(\displaystyle\int\cos^3x\,dx\)

(viii) \(\displaystyle\int\tan^3x\,dx\)

## Page 13

Recall \(\cos2x=\cos^2x-\sin^2x\), and \(\cos^2x=1-\sin^2x\). Thus,
\[
\cos2x=(1-\sin^2x)-\sin^2x=1-2\sin^2x,
\]
so
\[
\sin^2x=\frac{1-\cos2x}{2}.
\]

Therefore,
\[
\int\sin^2x\,dx
=\frac12\int(1-\cos2x)dx
=\frac12\left(x-\frac{\sin2x}{2}\right)+c
=\frac x2-\frac{\sin2x}{4}+c.
\]

## Page 14

Verify that \(\displaystyle\cos^2x=\frac{1+\cos2x}{2}\).

\[
\int\cos^2x\,dx
=\int\left(\frac{1+\cos2x}{2}\right)dx
=\frac12\int(1+\cos2x)dx
\]
\[
=\frac12\left(x+\frac{\sin2x}{2}\right)+c
=\frac x2+\frac{\sin2x}{4}+c.
\]

## Page 15

Recall \(1+\tan^2x=\sec^2x\), so \(\tan^2x=\sec^2x-1\).

\[
\int\tan^2x\,dx
=\int(\sec^2x-1)dx
=\tan x-x+c.
\]

## Page 16

(iv) \(\displaystyle\int\sin^2x\cos x\,dx\). Let \(u=\sin x\), \(du=\cos x\,dx\).

\[
\int\sin^2x\cos x\,dx=\int u^2du=\frac{u^3}{3}+c.
\]

Therefore,
\[
\int\sin^2x\cos x\,dx=\frac{\sin^3x}{3}+c.
\]

## Page 17

(v) \(\displaystyle\int\cos^2x\sin x\,dx\). Let \(u=\cos x\), \(du=-\sin x\,dx\).

\[
\int\cos^2x\sin x\,dx=-\int u^2du=-\frac{u^3}{3}+c.
\]

Therefore,
\[
\int\cos^2x\sin x\,dx=-\frac{\cos^3x}{3}+c.
\]

## Page 18

\[
\int\sin^3x\,dx=\int\sin^2x\sin x\,dx
=\int(1-\cos^2x)\sin x\,dx
\]
\[
=\int\sin x\,dx-\int\cos^2x\sin x\,dx
=-\cos x-\left(-\frac{\cos^3x}{3}+c\right).
\]

Therefore,
\[
\int\sin^3x\,dx=-\cos x+\frac{\cos^3x}{3}+c.
\]

## Page 19

\[
\int\cos^3x\,dx=\int\cos^2x\cos x\,dx
=\int(1-\sin^2x)\cos x\,dx
\]
\[
=\int\cos x\,dx-\int\sin^2x\cos x\,dx
=\sin x-\left(\frac{\sin^3x}{3}+c\right).
\]

Therefore,
\[
\int\cos^3x\,dx=\sin x-\frac{\sin^3x}{3}+c.
\]

## Page 20

\[
\int\tan^3x\,dx=\int\tan^2x\tan x\,dx
=\int(\sec^2x-1)\tan x\,dx
\]
\[
=\int\sec^2x\tan x\,dx-\int\tan x\,dx
=\int\tan x\sec^2x\,dx-\int\tan x\,dx.
\]

## Page 21

For \(\displaystyle\int\tan x\sec^2x\,dx\), let \(u=\tan x\), so \(du=\sec^2x\,dx\).

\[
\int\tan x\sec^2x\,dx=\int u\,du=\frac{u^2}{2}+c=\frac{\tan^2x}{2}+c.
\]

Hence,
\[
\int\tan^3x\,dx=\frac{\tan^2x}{2}-\int\tan x\,dx.
\]
The slide gives the final result as
\[
\int\tan^3x\,dx=\frac{\tan^2x}{2}+\ln\cos x+c.
\]

## Page 22

**Example 44: (G) Product of Trigonometric Functions of Different Angles. Integrate the following:**

(i) \(\displaystyle\int\cos2x\sin5x\,dx\)

(ii) \(\displaystyle\int\sin4x\cos\left(\frac12x\right)dx\)

## Page 23

(i) \(\displaystyle\int\cos2x\sin5x\,dx\).

Recall:
\[
\sin(A+B)=\sin A\cos B+\cos A\sin B\tag{1}
\]
\[
\sin(A-B)=\sin A\cos B-\cos A\sin B\tag{2}
\]

Equation (1) minus equation (2):
\[
\sin(A+B)-\sin(A-B)=2\cos A\sin B,
\]
so
\[
\cos A\sin B=\frac12[\sin(A+B)-\sin(A-B)].
\]

## Page 24

For \(\displaystyle\int\cos2x\sin5x\,dx\), let \(A=2x\) and \(B=5x\).

\[
\int\cos2x\sin5x\,dx
=\frac12\int[\sin7x-\sin(-3x)]dx
=\frac12\int(\sin7x+\sin3x)dx
\]
\[
=\frac12\left(-\frac{\cos7x}{7}-\frac{\cos3x}{3}\right)+c
=-\frac{\cos7x}{14}-\frac{\cos3x}{6}+c.
\]

## Page 25

(ii) \(\displaystyle\int\sin4x\cos\left(\frac12x\right)dx\).

Again,
\[
\sin(A+B)=\sin A\cos B+\cos A\sin B\tag{1}
\]
\[
\sin(A-B)=\sin A\cos B-\cos A\sin B\tag{2}
\]

Equation (1) plus equation (2):
\[
\sin(A+B)+\sin(A-B)=2\sin A\cos B,
\]
so
\[
\sin A\cos B=\frac12[\sin(A+B)+\sin(A-B)].
\]

## Page 26

For \(\displaystyle\int\sin4x\cos\left(\frac12x\right)dx\), let \(A=4x\), \(B=\frac12x\).

\[
\int\sin4x\cos\left(\frac12x\right)dx
=\frac12\int\left(\sin\frac92x+\sin\frac72x\right)dx
\]
\[
=\frac12\left(-\frac29\cos\frac92x-\frac27\cos\frac72x\right)+c
=-\frac19\cos\frac92x-\frac17\cos\frac72x+c.
\]

## Page 27

(i) \(\displaystyle\int\tan^2 3x\,dx\)

(ii) \(\displaystyle\int x\cosh x\,dx\)

(iii) \(\displaystyle\int\sin5x\sin3x\,dx\)

## MTH 102 — Applications of Integration

