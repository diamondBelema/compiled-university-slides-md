# 📐 MTH 102 Functions,

> Source: `Functions  Limits and continuity - Slidra.pptx` · 20 pages · text 20 · OCR 0


## Page 1

📐
MTH 102
Functions,
Limits &
Continuity
Your friendly survival guide to PAMO UniMed MTH 102 past questions
Samuell Software × PAMO UniMed • Credits: Samuell Sunny

## Page 2

🔧
PART 1 — FUNCTIONS
What they are, what the exam asks, and how to slay it 🎯
Samuell Software × PAMO UniMed • MTH 102 Study Deck

## Page 3

📖 What IS a Function?
Definition: A function is a set of ordered pairs (x, y) where NO two pairs share the same first element (x).
🍔 THE VENDING MACHINE ANALOGY
You press ONE button → you get ONE item.
If pressing button A gives you BOTH
crisps AND chocolate, it's BROKEN.
A function works exactly like a
PERFECT vending machine!
✅ FUNCTION
{(0,2),(1,3),(2,7)} → each x is unique
❌ NOT A FUNCTION
{(0,2),(0,3),(1,7)} → x=0 appears TWICE!
🚨 EXAM PATTERN — Q1 on every past paper!
"Which of the following set of ordered pairs is a function?"
TRICK: scan for repeated x-values. If you find one → NOT a function. Simple as that!
Samuell Software × PAMO UniMed

## Page 4

🧩 Past Question Drill — Identifying Functions
Q: Which of the following is a function? (Quiz 1, 2019/2020 & CA Test 1, 2020/2021)
(a)
{(0,2),(1,3),(-2,7)}
✅ YES — all x values unique
(b)
{(1,2),(1,3),(-2,7)}
❌ NO — x=1 appears twice
(c)
{(1,2),(0,3),(0,7)}
❌ NO — x=0 appears twice
(d)
{(-2,2),(0,3),(-2,7)}
❌ NO — x=-2 appears twice
💡 KEY RULE: Look at the FIRST element (x) of each pair. If any value repeats → NOT a function!
Samuell Software × PAMO UniMed

## Page 5

🗺️ Domain & Range — Know Your Territory
DOMAIN
All allowed INPUT values (x)
The set of all first elements
RANGE
All possible OUTPUT values (y)
The set of all second elements
🎯 EXAM TYPES for Domain (these 3 show up every session!)
TYPE 1 — Polynomial
f(x) = x² + 5x + 6
Domain = ℝ
(ALL real numbers)
Polynomials are
defined everywhere!
TYPE 2 — Fraction
f(x) = 1/(x-2)
Denominator ≠ 0
x - 2 ≠ 0 → x ≠ 2
Domain = ℝ\{2}
or {x: x ≠ 2}
TYPE 3 — Square Root
f(x) = √(4 - x²)
Inside ≥ 0:
4 - x² ≥ 0
x² ≤ 4 → |x| ≤ 2
Domain = [-2, 2]
Samuell Software × PAMO UniMed

## Page 6

🔍 Past Question — Domain of f(x) = √(4-x²)
This question appeared in MULTIPLE past papers! CA Test 1 (2020/21, 2021/22)
Q: What is the domain of the function f(x) = √(4 - x²)?
🪜 STEP-BY-STEP SOLUTION:
STEP 1
For square roots, whatever is INSIDE must be ≥ 0
So set: 4 - x² ≥ 0
STEP 2
Rearrange: x² ≤ 4
Take square root both sides: |x| ≤ 2
STEP 3
This means: -2 ≤ x ≤ 2
Write as: x ∈ [-2, 2] or -2 ≤ x ≤ 2
✅ ANSWER: (b) -2 ≤ x ≤ 2 (also written as [-2, 2])
Samuell Software × PAMO UniMed

## Page 7

🎭 Special Functions — The Exam Favourites
These 4 function types appear as MCQ identification questions every session!
📏 Signum Function
sgn(x)
Returns +1 (x>0), 0 (x=0), -1 (x<0)
Like a direction detector!
🪜 Heaviside Function
H(x)
Returns 1 if x ≥ 0, returns 0 if x < 0
Like an ON/OFF switch at zero.
📐 Modulus Function
|x|
Always returns POSITIVE value.
|3|=3, |-5|=5, |0|=0
📈 Linear Function
f(x) = ax + b
Straight line graph.
Slope=a, y-intercept=b
Samuell Software × PAMO UniMed

## Page 8

🔄 Inverse Functions — Run the Machine Backwards
If f(x) = y then f⁻¹(y) = x — the inverse swaps input & output!
📋 3-STEP METHOD (works for every linear inverse question):
1
Replace f(x) with y
f(x) = 3x + 20 → y = 3x + 20
2
Make x the subject
y - 20 = 3x → x = (y - 20)/3
3
Swap x and y
y = (x - 20)/3 → f⁻¹(x) = x/3 - 20/3
📌 Exam example: f(x) = 3x + 20 → f⁻¹(x) = x/3 - 20/3 (Answer: x/3 - 20/3)
Samuell Software × PAMO UniMed

## Page 9

🔗 Composite Functions — Chaining Functions Together
(f∘g)(x) = f(g(x)) means: plug g(x) into f as the input. Think INSIDE OUT! 🧅
Given: f(x) = 3x + 1 and g(x) = x² + 1
f∘g = f(g(x))
= f(x²+1) [replace x in f with g(x)]
= 3(x²+1) + 1
= 3x² + 3 + 1 = 3x² + 4
g∘f = g(f(x))
= g(3x+1) [replace x in g with f(x)]
= (3x+1)² + 1
= 9x² + 6x + 1 + 1 = 9x² + 6x + 2
f∘f = f(f(x))
= f(3x+1) [replace x in f with f(x)]
= 3(3x+1) + 1
= 9x + 3 + 1 = 9x + 4
⚠️ NOTE: f∘g ≠ g∘f (order matters!) — f∘g is NOT the same as the product f×g
Samuell Software × PAMO UniMed

## Page 10

♾️
PART 2 — LIMITS
Getting close without actually arriving... the maths of 'almost there' 🚀
Samuell Software × PAMO UniMed • MTH 102 Study Deck

## Page 11

♾️ What is a Limit?
lim
x→a
f(x) = L means: as x gets VERY CLOSE to 'a' (but never equals a),
f(x) gets very close to L.
🍕 PIZZA ANALOGY
You're walking towards a pizza.
Your limit as you approach the
pizza is the pizza itself —
but you might get interrupted
before you actually eat it!
The LIMIT is where you're
HEADED, not where you ARE.
3 METHODS TO EVALUATE LIMITS
1️⃣ Direct Sub
Just plug in x=a. If you get a number → done!
2️⃣ Factorize
If 0/0, factorize top & bottom, cancel, then sub.
3️⃣ Rationalize
If 0/0 with √, rationalize the numerator/denominator.
🚨 EXAM ALERT: If plugging x=a gives 0/0 → DON'T STOP THERE! You must factorize or rationalize.
0/0 is called INDETERMINATE FORM. It's a signal to do more work!
Samuell Software × PAMO UniMed

## Page 12

🧮 Limit Method 1 — Direct Substitution
The easiest case: just plug in the value of x!
Q: lim (x→3) [x² + 4]
Ans: 13
Plug in x = 3:
= (3)² + 4
= 9 + 4 = 13
💡 Polynomial — always direct sub!
Q: lim (x→2) [x³ - 2x + 1]
Ans: 5
Plug in x = 2:
= (2)³ - 2(2) + 1
= 8 - 4 + 1 = 5
💡 Polynomial — always direct sub!
Q: lim (x→∞) [20x² + 5] / [4x² - 7x + 3]
Ans: 5
Divide top & bottom by x²:
= [20 + 5/x²] / [4 - 7/x + 3/x²]
As x→∞, all 1/xⁿ → 0
= 20/4 = 5
💡 Limits at Infinity — divide by highest power!
Samuell Software × PAMO UniMed

## Page 13

✂️ Limit Method 2 — Factorize (When you get 0/0)
⚠️ Getting 0/0? Don't panic! It just means FACTORIZE → CANCEL → SUBSTITUTE
Example from past papers: lim(x→4) [x² - 16] / [x - 4]
1
Try Direct Sub:
x=4: (16-16)/(4-4) = 0/0 → INDETERMINATE! Must factorize.
2
Factorize Numerator:
x² - 16 = (x+4)(x-4) ← difference of two squares!
3
Cancel Common Factor:
[(x+4)(x-4)] / (x-4) = (x+4) ← cancel the (x-4)
4
Now Substitute:
lim(x→4) (x+4) = 4+4 = 8 ✅
This exact question (lim x→4 of (x²-16)/(x-4)) appeared in CA Test 1, 2021/2022!
Samuell Software × PAMO UniMed

## Page 14

🌌 Limits at Infinity — The BIG Picture
KEY RULE: Divide EVERYTHING by the highest power of x in the denominator.
Then use: as x→∞, any term with x in the denominator → 0
🎯 This exact format appears every single year!
WORKED: lim(x→∞) [20x² + 5] / [4x² - 7x + 3]
Divide top and bottom by x² (highest power):

= [20 + 5/x²] / [4 - 7/x + 3/x²]

As x → ∞: 5/x² → 0, 7/x → 0, 3/x² → 0

= [20 + 0] / [4 - 0 + 0] = 20/4 = 5 ✅
ANSWER: (c) 5 — This appeared in Quiz 1 (2019/20), CA Test 1 (2020/21), CA Test 1 (2021/22)!
Samuell Software × PAMO UniMed

## Page 15

👈👉 One-Sided Limits — Left vs Right
👈 LEFT-HAND LIMIT
lim(x→a⁻) f(x)
Approaching 'a' from the LEFT
(coming from smaller values)
Written with minus sign: x→a⁻
👉 RIGHT-HAND LIMIT
lim(x→a⁺) f(x)
Approaching 'a' from the RIGHT
(coming from larger values)
Written with plus sign: x→a⁺
🔑 KEY RULE: lim f(x) EXISTS only if lim(x→a⁻) f(x) = lim(x→a⁺) f(x)
🧠 Exam question type on right-hand limit:
Q: Identify the RIGHT-HAND LIMIT of f(x) as x approaches 'a'
(a) lim(x→a) f(x) (b) lim(x→a⁺) f(x) ✅ (c) lim(x→a⁻) f(x) (d) lim(x→∞) f(x)
Answer: (b) — The '+' superscript means approaching from the RIGHT. Simple!
Samuell Software × PAMO UniMed

## Page 16

🔗
PART 3 — CONTINUITY
When can you draw a function without lifting your pen? ✏️
Samuell Software × PAMO UniMed • MTH 102 Study Deck

## Page 17

🔗 Continuity — The 3 Golden Rules
f(x) is CONTINUOUS at x = a if ALL 3 conditions hold.
✏️ Imagine drawing a graph WITHOUT lifting your pen — that's continuity!
1
f(a) is DEFINED
You can actually calculate f(a).
If f(a) = undefined → DISCONTINUOUS!
Example fail: f(x)=1/(x-2) at x=2 → 1/0 = undefined ❌
2
lim(x→a) f(x) EXISTS
The limit from left = limit from right.
Both one-sided limits must be equal.
If they differ → limit does not exist ❌
3
lim(x→a) f(x) = f(a)
The limit must EQUAL the function value.
What you're approaching = what's actually there.
All 3 must hold! ✅
Samuell Software × PAMO UniMed

## Page 18

🧪 Continuity — Rules & Past Question Practice
Q (CA Test 1, 2020/21): Which of the following is NOT a rule for f(x) to be continuous at point c?
(a)
lim(x→c) f(x) exists
(b)
f(c) is defined
(c)
Its graph must be unbroken at c
(d)
lim(x→c) f(x) ≠ f(c)
❌ ANSWER
→ THIS is the WRONG rule — continuity REQUIRES them to be EQUAL!
(e)
None of the above
Samuell Software × PAMO UniMed

## Page 19

⚡ MEGA CHEAT SHEET — Functions & Limits at a Glance
✅
Function?
No repeated x-values. (0,1),(0,2) = NOT a function!
🗺️
Domain (√)?
Set inside ≥ 0. Solve for x. Domain = result interval.
➗
Domain (frac)?
Set denominator ≠ 0. Exclude that x value from ℝ.
🔄
Inverse?
y=f(x) → solve for x → swap x&y. 3-step process.
🔗
Composite?
(f∘g)(x) = f(g(x)) — substitute g(x) into f.
🎯
Limit (poly)?
Direct substitution. Plug in x=a. Done!
0/0
Limit (0/0)?
FACTORIZE → CANCEL → SUBSTITUTE. Never stop at 0/0!
♾️
Limit (∞)?
Divide by highest power of x. All 1/xⁿ → 0 as x→∞.
👈👉
One-sided?
Limit exists ONLY if left limit = right limit.
✏️
Continuity?
f(a) defined + limit exists + limit = f(a). All 3 needed!
Samuell Software × PAMO UniMed

## Page 20

🎓
You've got this!
Remember the 3 exam moves:
1. Check x-values for functions 2. Never stop at 0/0 for limits 3. Test all 3 conditions for continuity
Samuell Software × PAMO UniMed • Credits: Samuell Sunny
