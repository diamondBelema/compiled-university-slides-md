# MTH 102 Slides.2pptx

> Source: `MTH 102 Slides.2pptx (2).pptx` · 35 pages · text 35 · OCR 0


## Page 1

PAMO UNIVERSITY OF MEDICAL SCIENCES, PORT HARCOURT
Course Code: MTH 102
Course Title: Elementary Mathematics ll
Units: 3
SEMESTER: Second Semester
SESSION: 2024/2025 Academic Session
LECTURE PERIODS: MON. 3-5PM; TUES. 9-12 NOON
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

The concept of limits describes what happens to a function \(f(x)\) as its variable \(x\) approaches a particular number \(a\). This is denoted by

\[
\lim_{x\to a}f(x).
\]

The notation \(\lim_{x\to3}f(x)=9\) is interpreted as: the function \(f(x)\) gets closer and closer to 9 as the variable \(x\) approaches 3.

## Page 5

For any constant \(c\) and any real number \(a\),

\[
\lim_{x\to a}c=c.
\]

Examples:

\[
\lim_{x\to3}5=5,\qquad \lim_{x\to-7}5=5.
\]

## Page 6

\[
\lim_{x\to a}x=a.
\]

Suppose that \(\lim_{x\to a}f(x)\) and \(\lim_{x\to a}g(x)\) both exist, and let \(c\) be any constant; then the following apply. (The list of limit laws continues beyond this slide.)

## Page 7

Suppose the limits involved exist. For a constant \(c\):

1. Constant multiple law:
   \[
   \lim_{x\to a}[cf(x)]=c\lim_{x\to a}f(x).
   \]
2. Sum/difference law:
   \[
   \lim_{x\to a}[f(x)\pm g(x)]=\lim_{x\to a}f(x)\pm\lim_{x\to a}g(x).
   \]
3. Product law:
   \[
   \lim_{x\to a}[f(x)g(x)]=\left[\lim_{x\to a}f(x)\right]\left[\lim_{x\to a}g(x)\right].
   \]
4. Quotient law:
   \[
   \lim_{x\to a}\frac{f(x)}{g(x)}=\frac{\lim_{x\to a}f(x)}{\lim_{x\to a}g(x)}.
   \]

## Page 8

1. \(\displaystyle\lim_{x\to2}(4x^3-2x^2+1)\)
2. \(\displaystyle\lim_{x\to-1}\left(\frac{2x^2+1}{x+2}\right)\)
3. \(\displaystyle\lim_{x\to4}\left(\frac{x^2-x-12}{x-4}\right)\)
4. \(\displaystyle\lim_{x\to0}\left(\frac{\sqrt{x+3}-\sqrt3}{x}\right)\)

## Page 9

**(i)**

\[
\lim_{x\to2}(4x^3-2x^2+1)=4(2)^3-2(2)^2+1
=4(8)-2(4)+1=32-8+1=25.
\]

**(ii)**

\[
\lim_{x\to-1}\frac{2x^2+1}{x+2}
=\frac{2(-1)^2+1}{-1+2}=\frac31=3.
\]

## Page 10

Direct substitution gives \(0/0\), so factor the numerator:

\[
\lim_{x\to4}\frac{x^2-x-12}{x-4}
=\lim_{x\to4}\frac{(x+3)(x-4)}{x-4}
=\lim_{x\to4}(x+3)=4+3=7.
\]

## Page 11

For

\[
\lim_{x\to0}\frac{\sqrt{x+3}-\sqrt3}{x},
\]

direct substitution gives zero in both numerator and denominator. Rationalize the numerator by multiplying by the conjugate:

\[
\frac{\sqrt{x+3}-\sqrt3}{x}
\cdot\frac{\sqrt{x+3}+\sqrt3}{\sqrt{x+3}+\sqrt3}.
\]

## Page 12

\[
\frac{\sqrt{x+3}-\sqrt3}{x}
=\frac{(x+3)-3}{x(\sqrt{x+3}+\sqrt3)}
=\frac{x}{x(\sqrt{x+3}+\sqrt3)}
=\frac1{\sqrt{x+3}+\sqrt3}.
\]

Therefore,

\[
\lim_{x\to0}\frac{\sqrt{x+3}-\sqrt3}{x}
=\frac1{\sqrt{0+3}+\sqrt3}
=\frac1{2\sqrt3}.
\]

## Page 13

Infinity \((\infty)\) is a symbol used to represent a very, very large number.

\[
\frac1{10}=0.1,\qquad \frac1{1000}=0.001,\qquad
\frac1{100000}=0.00001\approx0.
\]

This implies that

\[
\frac1\infty=0,\qquad \frac1{-\infty}=0,\qquad
\frac{10000000}{\infty}=0,\quad\text{etc.}
\]

## Page 14

1. \(\displaystyle\lim_{x\to+\infty}(2x^{11}-5x^6+3x^2+1)\)
2. \(\displaystyle\lim_{x\to-\infty}(3x^4-x^2+x-7)\)
3. \(\displaystyle\lim_{x\to-\infty}(2x^3-12x^2+x+1)\)
4. \(\displaystyle\lim_{x\to+\infty}\left(\frac{2x+5}{x^2-7x+3}\right)\)

## Page 15

\[
2x^{11}-5x^6+3x^2+1
=x^{11}\left(2-\frac5{x^5}+\frac3{x^9}+\frac1{x^{11}}\right).
\]

As \(x\to+\infty\), the fractions \(5/x^5\), \(3/x^9\), and \(1/x^{11}\) all approach zero. Thus the factor in parentheses approaches 2.

## Page 16

Since \(x^{11}\to\infty\) as \(x\to\infty\),

\[
\lim_{x\to+\infty}(2x^{11}-5x^6+3x^2+1)
=\lim_{x\to+\infty}(2x^{11})=+\infty.
\]

For (ii):

\[
\lim_{x\to-\infty}(3x^4-x^2+x-7)
=\lim_{x\to-\infty}x^4\left(3-\frac1{x^2}+\frac1{x^3}-\frac7{x^4}\right)
=\lim_{x\to-\infty}3x^4=+\infty.
\]

## Page 17

**(iii)**

\[
\lim_{x\to-\infty}(2x^3-12x^2+x+1)
=\lim_{x\to-\infty}x^3\left(2-\frac{12}{x}+\frac1{x^2}+\frac1{x^3}\right)
=\lim_{x\to-\infty}2x^3=-\infty.
\]

**(iv)**

\[
\lim_{x\to+\infty}\frac{2x+5}{x^2-7x+3}
=\lim_{x\to+\infty}\frac{2/x+5/x^2}{1-7/x+3/x^2}
=\frac{0+0}{1-0+0}=0.
\]

## Page 18

Show that

\[
\lim_{x\to+\infty}\frac{4x-1}{\sqrt{x^2+2}}=4.
\]

Divide numerator and denominator by \(x\):

\[
\lim_{x\to+\infty}\frac{4-1/x}{\sqrt{(x^2+2)/x^2}}
=\lim_{x\to+\infty}\frac{4-1/x}{\sqrt{1+2/x^2}}
=\frac{4-0}{\sqrt{1+0}}=4.
\]

\[
\therefore\lim_{x\to+\infty}\frac{4x-1}{\sqrt{x^2+2}}=4.
\]

## Page 19

1. Evaluate \(\displaystyle\lim_{x\to+\infty}\frac{7x-4}{\sqrt{x^3+5}}\).
2. Show that \(\displaystyle\lim_{x\to2}\frac{x^3-8}{x-2}=12\).

## Page 20

Divide through by \(x^{3/2}\):

\[
\lim_{x\to+\infty}\frac{7x-4}{\sqrt{x^3+5}}
=\lim_{x\to+\infty}
\frac{7/\sqrt{x}-4/x^{3/2}}{\sqrt{1+5/x^3}}
=\frac{0-0}{\sqrt{1+0}}=0.
\]

\[
\therefore\lim_{x\to+\infty}\frac{7x-4}{\sqrt{x^3+5}}=0.
\]

## Page 21

Direct substitution gives \(0/0\), so factor the difference of cubes:

\[
\lim_{x\to2}\frac{x^3-8}{x-2}
=\lim_{x\to2}\frac{(x-2)(x^2+2x+4)}{x-2}
=\lim_{x\to2}(x^2+2x+4)
=4+4+4=12.
\]

\[
\therefore\lim_{x\to2}\frac{x^3-8}{x-2}=12.
\]

## Page 22

Let \(c\) be a real number and let \(x>c\). This shows that \(x\) lies to the right side of \(c\).

The right-hand limit of a function \(f(x)\) as \(x\) approaches \(c\) is denoted by

\[
\lim_{x\to c^+}f(x)
\quad\text{or}\quad
\lim_{x\downarrow c}f(x).
\]

The notations on the next slide indicate that \(x\) approaches \(c\) from the left.

## Page 23

The left-hand limit is denoted by

\[
\lim_{x\to c^-}f(x)
\quad\text{or}\quad
\lim_{x\uparrow c}f(x),
\]

indicating that \(x\) approaches \(c\) from the left.

**Example 14:** Find the one-sided limits

\[
\text{(i) }\lim_{x\to2^+}f(x),\qquad
\text{(ii) }\lim_{x\to2^-}f(x),
\]

if

\[
f(x)=\begin{cases}
7x-2,&x>2,\\
3x+5,&x<2.
\end{cases}
\]

## Page 24

is the number
(if any) that approaches , as
approaches . Note that the (+) sign
which is the superscript of and the
downward point arrow both indicate
that approaches from the right hand side. Similarly, the left hand limit

## Page 25

\[
\text{(i)}\quad\lim_{x\to2^+}f(x)=7(2)-2=14-2=12.
\]

\[
\text{(ii)}\quad\lim_{x\to2^-}f(x)=3(2)+5=6+5=11.
\]

Since

\[
\lim_{x\to2^+}f(x)\ne\lim_{x\to2^-}f(x),
\]

the two-sided limit \(\lim_{x\to2}f(x)\) does not exist.

## Page 26

The limit of a function \(f\) exists if and only if the left-hand limit and right-hand limit both exist and are equal. Their common value is the limit of the function:

\[
\lim_{x\to c}f(x)=\lim_{x\to c^+}f(x)=\lim_{x\to c^-}f(x),
\]

or, using the alternate arrows,

\[
\lim_{x\to c}f(x)=\lim_{x\downarrow c}f(x)=\lim_{x\uparrow c}f(x).
\]

---

*Note: The visible slide set skips source page numbers 024 and 028; this file follows the uploaded slides and retains the provided filenames.*

## Page 27

only if the left hand limit and right hand limit both exist and are equal. Their common value is the limit of the function f, that is

$\lim_{x\to c} f(x) =\lim_{x\to c^+} f(x) =\lim_{x\to c^-} f(x)$

or

$\lim_{x\to c} f(x) =\lim_{x\downarrow c} f(x) =\lim_{x\uparrow c} f(x)$

## Page 28

ATTENTION!!!
CONSIDER THE FOLLOWING PROBLEMS:
OBSERVE THAT WE CAN NOT SOLVE THESE PROBLEMS USING THE METHODS WE HAD STUDIED. AN APPROPRIATE TECHNIQUE FOR SOLVING THESE PROBLEMS IS KNOWN AS THE L’HOPITAL’S RULE.
THIS RULE INVOLVES THE DERIVATIVES
(DIFFERENTIATION) OF THE FUNCTIONS .
THEREFORE, WE WILL RECONSIDER THESE
PROBLEMS AFTER WE HAD STUDIED DIFFERENTIATION

## Page 29

A function \(f(x)\) is said to be continuous at a point \(x=a\) if the following conditions are satisfied:

1. \(f(a)\) is defined.
2. \(\displaystyle\lim_{x\to a}f(x)\) exists.
3. \(\displaystyle\lim_{x\to a}f(x)=f(a)\).

Otherwise, \(f(x)\) is said to be discontinuous at \(x=a\).

## Page 30

Determine whether

\[
f(x)=\frac{x^2+2x-3}{x-1}
\]

is continuous at \(x=1\).

## Page 31

\[
f(1)=\frac{1^2+2(1)-3}{1-1}=\frac00,
\]

so \(f(1)\) is undefined. Hence, the function is not continuous at \(x=1\).

## Page 32

Show that the polynomial

\[
p(x)=3x^3-x+5
\]

is continuous at \(x=2\).

The three criteria are verified:

1. \(p(2)=3(2)^3-2+5=24-2+5=27\).
2. \(\displaystyle\lim_{x\to2}p(x)=\lim_{x\to2}(3x^3-x+5)=27\).
3. \(\displaystyle\lim_{x\to2}p(x)=p(2)=27\).

Therefore \(p(x)\) is continuous at \(x=2\).

## Page 33

Show that

\[
f(x)=\frac{x+1}{x-2}
\]

is continuous at \(x=3\).

\[
f(3)=\frac{3+1}{3-2}=4,
\]

and

\[
\lim_{x\to3}f(x)
=\frac{\lim_{x\to3}(x+1)}{\lim_{x\to3}(x-2)}
=\frac{3+1}{3-2}=4.
\]

Since \(\lim_{x\to3}f(x)=f(3)=4\), the function is continuous at \(x=3\).

## Page 34

Find the points of discontinuity of

\[
f(x)=\frac{3x+5}{x^2-3x-4}.
\]

The function is discontinuous when its denominator is zero:

\[
x^2-3x-4=0\implies(x+1)(x-4)=0.
\]

Therefore, \(x=-1\) and \(x=4\) are points of discontinuity.

## Page 35

1. Determine the limits:
   - (i) \(\displaystyle\lim_{x\to1}\frac{x^2-1}{x-1}\)
   - (ii) \(\displaystyle\lim_{x\to1}\frac{(x-2)^3}{x^3-4x^2+4x}\)
   - (iii) \(\displaystyle\lim_{x\to1}\frac{x-1}{\sqrt{x}-1}\)
   - (iv) \(\displaystyle\lim_{x\to-\infty}\frac{x+7}{3x+5}\)
2. Is the function
   \[
   f(x)=\frac{5x^3+7x-11}{2x-1}
   \]
   continuous at \(x=\frac12\)?

