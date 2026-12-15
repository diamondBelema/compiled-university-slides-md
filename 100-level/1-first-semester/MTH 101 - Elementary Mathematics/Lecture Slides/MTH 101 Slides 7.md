# MTH 101 Slides 7

> Source: `MTH 101 Slides 7.pptx` · 29 pages · text 29 · OCR 0


## Page 1

PAMO UNIVERSITY OF MEDICAL SCIENCES, PORT HARCOURT
Course Code: MTH 101
Course Title: Elementary Mathematics l
Units: 3
SEMESTER: First Semester
SESSION: 2025/2026 Academic Session
LECTURE PERIODS: MON. 3-5 PM; TUES. 9-12 NOON
LECTURE VENUE:SIR SIMINALAYE LECTURE THEATRE LECTURER: Dr. Zuonaki Ongodiebi
Contacts: 08032555521, ozuonaki@pums.edu.ng; zuonaki@ndu.edu.ng; zuonaki2bribai@gmail.com
Lecture Slides by Dr. Zuonaki Ongodiebi

## Page 2

COURSE OUTLINE
Elementary Set Theory and Number System
Indices and Logarithm
Simple Inequalities
Theory of Quadratic Equations
Sequences and Series
Permutation and Combination
Binomial Theorem
Polynomials and their factorization
Partial Fraction
Trigonometry
Complex Number and Surd
Lecture Slides by Dr. Zuonaki Ongodiebi

## Page 3

Text Books
Introductory University Mathematics l: Algebra and Trigonometry. Edited by J. C. Amazigo.
Engineering Mathematics by K. A. Stroud
Relevant online materials
Lecture Slides by Dr. Zuonaki Ongodiebi

## Page 4

# Binomial Theorem

**Definition:** Binomial theorem is a rule for expanding $(x+y)^n$ credited to the French Mathematician and Physicist Blaise Pascal (1623-1662). As the name implies, it is an expansion of two terms (binomial expression).

## Page 5

$(x+y)^0=1$

$(x+y)^1=x+y$

$(x+y)^2=(x+y)(x+y)$

$=x^2+xy+yx+y^2$

$=x^2+2xy+y^2$

$(x+y)^3=(x+y)^2(x+y)$

$=(x^2+2xy+y^2)(x+y)$

$=x^3+x^2y+2x^2y+2xy^2+xy^2+y^3$

$=x^3+3x^2y+3xy^2+y^3$

## Page 6

$(x+y)^4=(x+y)^3(x+y)$

$=(x^3+3x^2y+3xy^2+y^3)(x+y)$

$=x^4+x^3y+3x^3y+3x^2y^2+3x^2y^2+3xy^3+xy^3+y^4$

$=x^4+4x^3y+6x^2y^2+4xy^3+y^4$

## Page 7

$(x+y)^5=(x+y)^4(x+y)$

$=(x^4+4x^3y+6x^2y^2+4xy^3+y^4)(x+y)$

$=x^5+x^4y+4x^4y+4x^3y^2+6x^3y^2+6x^2y^3+4x^2y^3+4xy^4+xy^4+y^5$

$=x^5+5x^4y+10x^3y^2+10x^2y^3+5xy^4+y^5$

## Page 8

**Remarks:**

1. The sum of the powers of $x$ and $y$ is a constant and is equal to $n$ (i.e. the degree of the expansion)
2. When the power of $x$ is in decreasing order, that of $y$ is in increasing order.
3. The coefficients of the expansion is symmetric about the center.

Observe that as $n$ increases, the expansion becomes more tedious. Suppose we are to expand $(x+y)^{20}$ then we know we are in for a very tedious work, which necessitates the application of binomial theorem. But before then, let us investigate the coefficients of each term in our earlier expansions.

## Page 9

$n=0\quad 1$

$n=1\quad 1\quad 1$

$n=2\quad 1\quad 2\quad 1$

$n=3\quad 1\quad 3\quad 3\quad 1$

$n=4\quad 1\quad 4\quad 6\quad 4\quad 1$

$n=5\quad 1\quad 5\quad 10\quad 10\quad 5\quad 1$

The presentation above is known as Pascal’s triangle which by the principle of combination is written as:

## Page 10

$n=0\quad \binom00$

$n=1\quad \binom10\quad \binom11$

$n=2\quad \binom20\quad \binom21\quad \binom22$

$n=3\quad \binom30\quad \binom31\quad \binom32\quad \binom33$

$n=4\quad \binom40\quad \binom41\quad \binom42\quad \binom43\quad \binom44$

$n=5\quad \binom50\quad \binom51\quad \binom52\quad \binom53\quad \binom54\quad \binom55$

## Page 11

**Example:** Expand $(x+y)^6$

**Solution:** First construct the Pascal’s triangle given as:

$1$

$1\quad 1$

$1\quad 2\quad 1$

$1\quad 3\quad 3\quad 1$

$1\quad 4\quad 6\quad 4\quad 1$

$1\quad 5\quad 10\quad 10\quad 5\quad 1$

$1\quad 6\quad 15\quad 20\quad 15\quad 6\quad 1$

The coefficients of the expansion are the bold numbers.

Therefore,

$(x+y)^6=x^6+6x^5y+15x^4y^2+20x^3y^3+15x^2y^4+6xy^5+y^6$ **Easy?**

## Page 12

# General Binomial Theorem

The general binomial theorem in the expansion of $(x+y)^n$ is given as:

$(x+y)^n=x^n+{}^nC_1x^{n-1}y+{}^nC_2x^{n-2}y^2+{}^nC_3x^{n-3}y^3+\cdots+y^n=\displaystyle\sum_{r=0}^{n}\binom{n}{r}x^{n-r}y^r$

where $n$ is a positive integer.

## Page 13

**Example:** Expand the following binomial expressions:

(i) $(1+2x)^4$\quad (ii) $(x^2-y)^5$\quad (iii) $(1+x)^6$

**Solution:**

(i) $(1+2x)^4=1^4+{}^4C_1 1^3(2x)+{}^4C_2 1^2(2x)^2+{}^4C_3 1(2x)^3+(2x)^4$

$=1+4(2x)+6(4x^2)+4(8x^3)+16x^4$

$=1+8x+24x^2+32x^3+16x^4$

## Page 14

(ii) $(x^2-y)^5=(x^2)^5+{}^5C_1(x^2)^4(-y)+{}^5C_2(x^2)^3(-y)^2$

$+{}^5C_3(x^2)^2(-y)^3+{}^5C_4(x^2)(-y)^4+(-y)^5$

$=x^{10}-5x^8y+10x^6y^2-10x^4y^3+5x^2y^4-y^5$

(iii) $(1+x)^6=1^6+{}^6C_1 1^5x+{}^6C_2 1^4x^2+{}^6C_3 1^3x^3+{}^6C_4 1^2x^4+{}^6C_5 1x^5+x^6$

$=1+6x+15x^2+20x^3+15x^4+6x^5+x^6$

## Page 15

Observe that example (iii) is the easiest.

It is simply the product of the binomial coefficient and $x$ in ascending power. The presence of 1 in any binomial expansion, simplifies the problem. This is the gateway to the expansion of a binomial expression when $n$ is a negative integer or a rational number

## Page 16

# Binomial Expansion For A Negative Or A Rational Index

$(1+x)^n=1+{}^nC_1x+{}^nC_2x^2+{}^nC_3x^3+{}^nC_4x^4+\cdots$

$=1+\dfrac{n!}{(n-1)!1!}x+\dfrac{n!}{(n-2)!2!}x^2+\dfrac{n!}{(n-3)!3!}x^3+\dfrac{n!}{(n-4)!4!}x^4+\cdots$

$=1+\dfrac{n(n-1)!}{(n-1)!1!}x+\dfrac{n(n-1)(n-2)!}{(n-2)!2!}x^2+\dfrac{n(n-1)(n-2)(n-3)!}{(n-3)!3!}x^3+\dfrac{n(n-1)(n-2)(n-3)(n-4)!}{(n-4)!4!}x^4+\cdots$

$=1+nx+\dfrac{n(n-1)}{2!}x^2+\dfrac{n(n-1)(n-2)}{3!}x^3+\dfrac{n(n-1)(n-2)(n-3)}{4!}x^4+\cdots$

## Page 17

If \(n\) is a negative integer: \(n=-n\) [as printed; the slide appears to use \(-n\) as the negative index],

\[
(1+x)^{-n}=1-nx+\frac{(-n)(-n-1)}{2!}x^2+\frac{(-n)(-n-1)(-n-2)}{3!}x^3+\frac{(-n)(-n-1)(-n-2)(-n-3)}{4!}x^4+\cdots
\]

If \(n\) is a rational number: \(n=p/q\),

\[
(1+x)^{p/q}=1+\frac pqx+\frac{(p/q)(p/q-1)}{2!}x^2+\frac{(p/q)(p/q-1)(p/q-2)}{3!}x^3+\frac{(p/q)(p/q-1)(p/q-2)(p/q-3)}{4!}x^4+\cdots
\]

Footer: 12/15/2026 — Lecture Slides by Dr. Zuonaki Ongodiebie.

## Page 18

1. Find the first three terms of the expansion \((2+x)^3\).
2. Determine the coefficient of \(x^4\) in the expansion of \(\dfrac{1}{\sqrt[3]{1+3x}}\).
3. What is the coefficient of \(p^6\) in the expansion of \(\dfrac{1}{\sqrt[3]{2+p^3}}\)?
4. What is the term independent of \(y\) in the expansion of \(\left(\dfrac{x^4}{2y^6}+\dfrac{2y^6}{2x}\right)^{10}\)?
5. Determine the coefficient of \(x^2\) in the expansion of \((2-3x)^5(1+5x)^6\).
6. If the coefficient of \(x^4\) is equal to that of \(x^6\) in \((1+x^2+ax^3)^4\), what is the value of \(a\)?

## Page 19

**1.**
\[
(2+x)^3=2^3+3(2)^2x+3(2)x^2+x^3
=8+12x+6x^2+x^3.
\]
Therefore, the first three terms are \(8+12x+6x^2\).

**2.**
\[
\frac1{\sqrt[3]{1+3x}}=\frac1{(1+3x)^{1/3}}=(1+3x)^{-1/3}.
\]

Note:
\[
(1+x)^n=1+nx+\frac{n(n-1)}{2!}x^2+\frac{n(n-1)(n-2)}{3!}x^3+\frac{n(n-1)(n-2)(n-3)}{4!}x^4+\cdots
\]

Thus,
\[
(1+3x)^{-1/3}=1-\frac13(3x)+\frac{(-1/3)(-1/3-1)}{2!}(3x)^2+\frac{(-1/3)(-1/3-1)(-1/3-2)}{3!}(3x)^3+\frac{(-1/3)(-1/3-1)(-1/3-2)(-1/3-3)}{4!}(3x)^4+\cdots
\]

## Page 20

Now coefficient of \(x^4\) is
\[
\frac{(-1/3)(-1/3-1)(-1/3-2)(-1/3-3)}{4!}(3)^4
=\frac{(-1/3)(-4/3)(-7/3)(-10/3)}{24}(3)^4
=\frac{1\cdot4\cdot7\cdot10}{24}=\frac{70}{6}=\frac{35}{3}.
\]

## Page 21

\[
\frac1{\sqrt[3]{2+p^3}}=(2+p^3)^{-1/3}
=\left[2\left(1+\frac{p^3}{2}\right)\right]^{-1/3}
=2^{-1/3}\left(1+\frac{p^3}{2}\right)^{-1/3}.
\]

Using the binomial expansion,
\[
\left(1+\frac{p^3}{2}\right)^{-1/3}
=1-\frac13\left(\frac{p^3}{2}\right)
+\frac{(-1/3)(-4/3)}{2!}\left(\frac{p^3}{2}\right)^2+\cdots
=1-\frac{p^3}{6}+\frac{p^6}{18}+\cdots.
\]

Therefore,
\[
\frac1{\sqrt[3]{2+p^3}}=2^{-1/3}\left(1-\frac{p^3}{6}+\frac{p^6}{18}+\cdots\right),
\]
so the coefficient of \(p^6\) is
\[
\frac{2^{-1/3}}{18}=\frac{1}{18\sqrt[3]{2}}.
\]

## Page 22

The term independent of \(y\) in
\[
\left(\frac{x^4}{2y^6}+\frac{2y^6}{2x}\right)^{10}
\]
is obtained from the middle term (choose 5 of each term):
\[
{10\choose5}\left(\frac{x^4}{2y^6}\right)^5\left(\frac{2y^6}{2x}\right)^5
={10\choose5}\left(\frac{x^4\cdot2y^6}{2y^6\cdot2x}\right)^5
={10\choose5}\left(\frac{x^3}{2}\right)^5
=\frac{252}{32}x^{15}.
\]

## Page 23

Determine the coefficient of \(x^2\) in \((2-3x)^5(1+5x)^6\).

\[
(2-3x)^5(1+5x)^6
=(2^5-5(2^4)3x+10(2^3)(3x)^2+\cdots)(1+6(5x)+15(5x)^2+\cdots)
\]
\[
=(32-240x+720x^2+\cdots)(1+30x+375x^2+\cdots).
\]

The \(x^2\)-terms are
\[
12{,}000x^2-7{,}200x^2+720x^2=5{,}520x^2.
\]
Therefore, the coefficient of \(x^2\) is \(5{,}520\).

## Page 24

If the coefficient of \(x^4\) is equal to that of \(x^6\) in \((1+x^2+ax^3)^4\), what is the value of \(a\)?

\[
(1+x^2+ax^3)^4=[1+x^2(1+ax)]^4
\]
\[
=1+4x^2(1+ax)+6x^4(1+ax)^2+4x^6(1+ax)^3+x^8(1+ax)^4
\]
\[
=1+4x^2+4ax^3+6x^4+12ax^5+(6a^2+4)x^6+\cdots.
\]

The coefficient of \(x^4\) is 6. The coefficient of \(x^6\) is \(6a^2+4\).
\[
6=6a^2+4,\qquad 2=6a^2,\qquad a^2=\frac13.
\]
The slide gives \(a=\sqrt{1/3}=1/\sqrt3\).

## Page 25

**Example:** Find the 7th term in the expansion of \((x+5)^{15}\).

The \(k\)th term in the expansion of \((ax+b)^n\) is at \(r+1\), i.e. \(k=r+1\) or \(r=k-1\).

For the 7th term, \(r=7-1=6\). Hence,
\[
{15\choose6}x^{15-6}(5^6)=5005(15625)x^9=78{,}203{,}125x^9.
\]

In general, the \(k\)th term in the expansion of \((ax+b)^n\) is given by
\[
\frac{n!}{(n-k+1)!(k-1)!}(ax)^{n-k+1}b^{k-1}.
\]

## Page 26

**Example:** Determine the expansion of \(\dfrac1{1+x}\) up to the term with \(x^4\).

\[
\frac1{1+x}=(1+x)^{-1}
=1+x(-1)+\frac{(-1)(-2)}{2!}x^2+\frac{(-1)(-2)(-3)}{3!}x^3+\frac{(-1)(-2)(-3)(-4)}{4!}x^4+\cdots
\]
\[
=1-x+x^2-x^3+x^4-\cdots.
\]

## Page 27

**Example:** If
\[
(1+x)^{1/2}=1+\frac12x-\frac18x^2+\frac1{16}x^3+\cdots,
\]
determine the approximate value of \(\sqrt{26.5}\) to four decimal places.

\[
\sqrt{26.5}=(26.5)^{1/2}=(25+1.5)^{1/2}
=25^{1/2}\left(1+\frac{1.5}{25}\right)^{1/2}
=5(1+0.06)^{1/2}
\]
\[
=5\left[1+\frac12(0.06)-\frac18(0.06)^2+\frac1{16}(0.06)^3+\cdots\right]
=5(1+0.03-0.00045+0.0000135+\cdots)
\]
\[
=5(1.0295635)=5.1478175=5.1478\quad(\text{to 4 d.p.}).
\]

## Page 28

1. Obtain the first three terms of the expansion of \(\dfrac1{\sqrt{4-x}}\) and hence find the value of \(\dfrac1{\sqrt{3.98}}\), correct to 4 decimal places.
2. Find the values of \(n\) for which the coefficients of \(x^4\), \(x^5\) and \(x^6\) in the expansion \((1+x)^n\) are in arithmetic progression.

## Page 29

**(A) Area Under a Curve.** Consider the figure below.

Diagram labels: vertical axis \(y\); horizontal axis \(x\); curve \(y=f(x)\); shaded area between \(x=a\) and \(x=b\), under the curve and above the x-axis, labelled
\[
\int_a^b f(x)\,dx.
\]

