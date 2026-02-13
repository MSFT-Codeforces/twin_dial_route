**Twin Dial Route**

Time Limit: **1 seconds**

Memory Limit: **32 MB**

You have to build a route with $n$ checkpoints visited in fixed order:
$$C_1 \rightarrow C_2 \rightarrow \dots \rightarrow C_n.$$

Each checkpoint $C_i$ has two dial slots:

- Amber slot $A_i$
- Azure slot $Z_i$

You are given $2n$ numbered gear-cores $b_1,b_2,\dots,b_{2n}$. Even if some values are equal, gear-cores are considered **distinct** because their input indices differ.

You must place every gear-core into **exactly one** of the $2n$ slots $\{A_1,\dots,A_n,Z_1,\dots,Z_n\}$, so after placement each checkpoint $C_i$ has a pair $(A_i,Z_i)$.

For each $i=2,3,\dots,n$, the travel energy from checkpoint $C_{i-1}$ to $C_i$ is:
$$|A_i-A_{i-1}| + |Z_i-Z_{i-1}|.$$

The **total energy** is the sum of these values over all consecutive pairs.

For each test case, output:

1. the minimum possible total energy;
2. the number of distinct placements achieving this minimum, modulo $10^9+7$.

Two placements are considered different if there exists a gear-core $b_k$ that is assigned to a different slot.

**Input Format:-**

The first line contains an integer $t$ — the number of test cases.

For each test case:
- The first line contains an integer $n$ ($n \ge 2$).
- The second line contains $2n$ integers $b_1,b_2,\dots,b_{2n}$.

**Output Format:-**

For each test case, print one line:
```
min_energy ways
```
where `ways` is taken modulo $10^9+7$.

**Constraints:-**

- $1 \le t \le 2 \cdot 10^5$
- $2 \le n$
- $0 \le b_i \le 10^9$
- $\sum (2n)$ over all test cases $\le 2 \cdot 10^5$
**Examples:-**
 - **Input:**
```
5
2
0 1 0 1
2
3 5 8 13
2
2 2 9 9
2
7 7 7 7
2
0 1000000000 0 1000000000
```

 - **Output:**
```
0 8
7 8
0 8
0 24
0 8
```

 - **Input:**
```
1
7
1 2 2 3 3 3 4 4 5 5 6 7 7 8
```

 - **Output:**
```
7 768
```

**Note:-**
- In the first example, for test case 1 ($n=2$, values $\{0,0,1,1\}$), we can make the energy $0$ by keeping both dials constant across the two checkpoints, e.g. $(A_1,A_2)=(0,0)$ and $(Z_1,Z_2)=(1,1)$ (or swapped). Since gear-cores are distinct by index, this gives $2\cdot(2!\cdot 2!)=8$ optimal placements.

- In the first example, for test case 2 ($n=2$, values $\{3,5,8,13\}$), the energy is $|A_2-A_1|+|Z_2-Z_1|$, so we want to split the four numbers into two pairs with minimum sum of pair distances. Pairing adjacent sorted values works:
  $$(3,5)\ \text{and}\ (8,13)\Rightarrow 2+5=7.$$
  Either pair can be assigned to Amber/Azure (factor $2$), and each pair can be oriented in $2$ ways along checkpoints (factor $2\cdot 2$), so the number of optimal placements is $2\cdot 2\cdot 2=8$.

- In the first example, for test case 3 ($n=2$, values $\{2,2,9,9\}$), the minimum energy is again $0$ by choosing $(A_1,A_2)$ both equal to one value and $(Z_1,Z_2)$ both equal to the other (either way). Distinct indices among equal values give $2\cdot(2!\cdot 2!)=8$ optimal placements.

- In the first example, for test case 4 ($n=2$, values $\{7,7,7,7\}$), every placement has energy $0$. Since all $4$ gear-cores are distinct, the number of placements is simply $4!=24$.

- In the first example, for test case 5 ($n=2$, values $\{0,0,10^9,10^9\}$), we can set one dial to always be $0$ and the other to always be $10^9$, giving total energy $0$. As in test case 1, the count is $2\cdot(2!\cdot 2!)=8$.

- In the first example, for the standalone test ($n=7$), the minimum is achieved by splitting the multiset into two groups whose ranges add up to $7$:
  $$\{1,2,2,3,3,3,4\}\ (\text{range }3)\quad\text{and}\quad \{4,5,5,6,7,7,8\}\ (\text{range }4),$$
  so the minimum energy is $3+4=7$ (place each dial’s assigned values in nondecreasing or nonincreasing order along checkpoints). For the number of optimal placements:
  1) choose which dial gets the lower-range group (factor $2$);
  2) choose which of the two distinct "4" cores goes to that group (factor $2$);
  3) for each dial, choose increasing/decreasing (factor $2$ each), and permute equal cores among equal-value positions: for $\{1,2,2,3,3,3,4\}$ this contributes $2!\cdot 3!=12$ per direction, and for $\{4,5,5,6,7,7,8\}$ it contributes $2!\cdot 2!=4$ per direction.
  
  Hence the total number of optimal placements is
  $$2\cdot 2\cdot (2\cdot 12)\cdot (2\cdot 4)=768.$$