# Evaluative Conditioning Experiment – End-of-Semester Lab Test (Introduction to Programming)

This repository provides the required structure for the end-of-semester lab assignment.  
Use **`app.py`** for the application code and **`tests.py`** for the unit tests. You may add additional files if needed.

---

## 📌 Assignment Overview

Create a Python console program that simulates a classic **Evaluative Conditioning** psychology experiment (Staats & Staats, 1958), in which neutral made-up names (**Conditioned Stimuli — CS**) are paired with positive or negative words (**Unconditioned Stimuli — US**).

Your program must:

- Collect **Pre-Test liking ratings** (`1–7`) for **4 fixed CS names**.
- Run a **Conditioning Phase** displaying **8 fixed CS–US pairs** (2 pairs per CS, in a fixed interleaved order — **no `random` module is required**), pausing with `input("Press Enter to continue...")` after each pair.
- Collect **Post-Test liking ratings** (`1–7`) for the same **4 CS names** (reusing the same rating function).
- *(Optional)* Run a **Contingency Awareness Check** (after the Post-Test) asking whether each CS was paired with positive (`1`) or negative (`2`) words.
- Compute the **change score** for each CS, the **mean change** for positive vs. negative CS items, and the **Global Evaluative Conditioning (EC) Effect**.
- Interpret the EC Effect as **Strong**, **Moderate**, or **Weak / None** using a **pure function**.
- Handle invalid inputs gracefully using `try/except`.
- Include at least one meaningful **unit test** in `tests.py` for a pure function.

---

## 🧩 Functional Requirements

### Stimuli & Conditioning Pairs (Fixed — No `random` Required)

The experiment uses **4 neutral made-up names (CS)**:
- **Positive condition:** `Liren`, `Soren`
- **Negative condition:** `Mavek`, `Talok`

During the Conditioning Phase, the program presents **8 fixed CS–US pairs** (each CS appears **twice**, paired with two different emotional words, in an interleaved order so no CS repeats consecutively):

1. `Liren` — `joy` *(positive)*
2. `Mavek` — `pain` *(negative)*
3. `Soren` — `love` *(positive)*
4. `Talok` — `fear` *(negative)*
5. `Mavek` — `anger` *(negative)*
6. `Liren` — `peace` *(positive)*
7. `Talok` — `grief` *(negative)*
8. `Soren` — `smile` *(positive)*

*(You may use these exact names and words, or choose your own 4 neutral names and 8 positive/negative words — keeping 2 positive CS, 2 negative CS, and 2 pairs per CS.)*

---

### Experiment Phases

1. **Phase 1 — Pre-Test Liking (`1–7`)**
   - For each of the 4 CS names, ask the user:  
     `How much do you like "<CS>"? (1 = Strongly dislike, 7 = Strongly like):`
   - Store all 4 pre-test scores.

2. **Phase 2 — Conditioning Phase (8 Pairs)**
   - Loop through all 8 CS–US pairs one by one and display each pair clearly on the screen (e.g., `Trial 1/8: Liren --- joy`).
   - Immediately after printing each pair, pause the program with `input("Press Enter to continue...")` so the user reads the pair and presses `Enter` to move to the next one.
   - You do **not** need to store or validate what the user types here — `input(...)` is simply used to pause the program until `Enter` is pressed.
   - **Tip:** Print a blank line (`print()`) or a divider between pairs so the console stays neat and easy to read.

   ```python
   for pair in pairs:
       print(pair["cs"], "---", pair["us"])
       input("Press Enter to continue...")
       print()
   ```

3. **Phase 3 — Post-Test Liking (`1–7`)**
   - Ask the exact same liking question (`1–7`) for each of the 4 CS names again.
   - **Tip:** Reuse the **same function** you wrote for Phase 1 to collect the post-test scores!

4. **Phase 4 (Optional) — Contingency Awareness Check (`1` or `2`)**
   - *This phase is **optional** (not required for full marks, but a great addition if you want to check whether the participant consciously remembered the pairings).*
   - If you include it, run it **after** the Post-Test (so you do not bias the liking ratings).
   - For each of the 4 CS names, ask:  
     `Was "<CS>" paired with positive (1) or negative (2) words?`
   - Compare each answer with the true condition (`1` for `"positive"`, `2` for `"negative"`) and count how many answers are correct.

---

## 📊 Scoring & Step-by-Step Formulas

Follow these exact steps to compute the final results:

### Step 1 — Change Score for Each CS
For each of the 4 names, compute how much liking changed from Pre-Test to Post-Test:

```text
change = post_score - pre_score
```

**Example:**
- `Liren` (positive): Pre = `4`, Post = `6` → `change = 6 - 4 = +2`
- `Soren` (positive): Pre = `3`, Post = `5` → `change = 5 - 3 = +2`
- `Mavek` (negative): Pre = `5`, Post = `3` → `change = 3 - 5 = -2`
- `Talok` (negative): Pre = `4`, Post = `3` → `change = 3 - 4 = -1`

---

### Step 2 — Mean Change per Condition (Positive vs. Negative)
Average the change scores separately for the 2 positive CS names and the 2 negative CS names:

```text
pos_mean_change = (change_Liren + change_Soren) / 2
neg_mean_change = (change_Mavek + change_Talok) / 2
```
*(In general: sum of changes in that condition divided by the number of CS items in that condition.)*

**Using the example above:**
- `pos_mean_change = (2 + 2) / 2 = +2.00`
- `neg_mean_change = (-2 + -1) / 2 = -1.50`

---

### Step 3 — Global Evaluative Conditioning Effect (`ec_effect`)
Subtract the negative condition mean change from the positive condition mean change:

```text
ec_effect = pos_mean_change - neg_mean_change
```

**Using the example above:**
- `ec_effect = 2.00 - (-1.50) = +3.50`

> **Why subtraction?** If positive names went up (`+2.00`) and negative names went down (`-1.50`), subtracting the negative number adds the two shifts together (`+3.50`). If both conditions went up by the exact same amount (e.g., `+1.00` and `+1.00`, just from familiarity), the difference is `0.00` — meaning no conditioning effect.

---

### Step 4 — Interpretation (Pure Function — Must Be Unit Tested)
Classify `ec_effect` using the following table:

| `ec_effect` Range | Interpretation | Meaning |
|---|---|---|
| **`>= 2.0`** | `Strong` | Strong evaluative conditioning effect |
| **`0.5` to `< 2.0`** | `Moderate` | Moderate evaluative conditioning effect |
| **`< 0.5`** | `Weak / None` | Weak, no, or reversed conditioning effect |

The interpretation logic **must be implemented as a pure function** (e.g., `interpret_effect(ec_effect)` that takes a number and returns `"Strong"`, `"Moderate"`, or `"Weak / None"`, with **no `input()` or `print()` inside**) and **unit tested** in `tests.py`.  
*(You may also write and test additional pure functions such as `compute_change(pre_score, post_score)` or `compute_ec_effect(pos_mean_change, neg_mean_change)`.)*

---

### Step 5 (Optional) — Awareness Check Score
*(Only needed if you implement optional Phase 4.)*

Compute the number and percentage of correct answers out of 4:

```text
awareness_pct = (correct_count / 4) * 100
```

- **`correct_count >= 3`** → `Passed`
- **`correct_count < 3`** → `Low awareness`

---

## 📤 Output Requirements

At the end of the experiment (Debriefing), your program must display:

- For each CS: the **name**, its **true condition** (`positive` / `negative`), **Pre score**, **Post score**, and **Change** (`post - pre`).
- The **Positive CS mean change** and **Negative CS mean change**.
- The **Global EC Effect** and its **Interpretation** (`Strong` / `Moderate` / `Weak / None`).
- *(Optional, if Phase 4 is implemented)* The **Awareness Check** result (correct count out of 4, percentage, and `Passed` / `Low awareness`).

---

## ✔️ Input Validation

Your program must handle invalid numeric inputs without crashing:

- If the input is **non-numeric**, show an error message and prompt the user again.
- If the input is **outside the valid range** (`1–7` for Pre-Test and Post-Test liking ratings, and `1–2` if you implement the optional Awareness Check), show an error message and prompt again.
- Use `try/except ValueError` inside a `while` loop.
- Note: The `input("Press Enter to continue...")` pause in Phase 2 does **not** require numeric validation — it simply waits for the user to press `Enter`.
- **Tip:** Write one reusable helper function, such as `get_valid_int(prompt, min_val, max_val)`, and use it for all numeric prompts!

---

## 🗂️ Data Structures (Optional Guide: Dictionaries vs. Lists)

> **Important:** Using **dictionaries** is recommended because it keeps related values neatly grouped together, **but it is completely optional**. Because dictionaries were not formally covered in class, you are free to use **lists** or **separate variables** instead. Below is a short guide if you would like to use dictionaries, followed by a simple list-only alternative.

### Option A (Recommended): Using Dictionaries

A **dictionary** stores `key: value` pairs inside curly braces `{}`. You access a value by writing its key in square brackets:

```python
# 1. Creating a dictionary and accessing values by key
item = {"cs": "Liren", "condition": "positive"}
print(item["cs"])         # Output: Liren
print(item["condition"])  # Output: positive

# 2. Storing and updating key-value pairs in a dictionary
pre_ratings = {}
pre_ratings["Liren"] = 4
pre_ratings["Mavek"] = 5
print(pre_ratings["Liren"])  # Output: 4

# 3. Looping through keys and values of a dictionary using .items()
for name, score in pre_ratings.items():
    print(name, score)
```

You can store the experiment data as **lists of dictionaries**:

```python
stimuli = [
    {"cs": "Liren", "condition": "positive"},
    {"cs": "Mavek", "condition": "negative"},
    {"cs": "Soren", "condition": "positive"},
    {"cs": "Talok", "condition": "negative"},
]

pairs = [
    {"cs": "Liren", "us": "joy"},
    {"cs": "Mavek", "us": "pain"},
    {"cs": "Soren", "us": "love"},
    {"cs": "Talok", "us": "fear"},
    {"cs": "Mavek", "us": "anger"},
    {"cs": "Liren", "us": "peace"},
    {"cs": "Talok", "us": "grief"},
    {"cs": "Soren", "us": "smile"},
]

# 4. Looping through a list of dictionaries
for item in stimuli:
    name = item["cs"]
    condition = item["condition"]
    print(name, "is", condition)

for pair in pairs:
    print(pair["cs"], "---", pair["us"])
```

---

### Option B (Alternative Without Dictionaries): Using Parallel Lists

If you prefer not to use dictionaries, you can store the same information in **parallel lists** and access matching items using the same index `i`:

```python
cs_names = ["Liren", "Mavek", "Soren", "Talok"]
cs_conditions = ["positive", "negative", "positive", "negative"]

pair_cs = ["Liren", "Mavek", "Soren", "Talok", "Mavek", "Liren", "Talok", "Soren"]
pair_us = ["joy", "pain", "love", "fear", "anger", "peace", "grief", "smile"]

# Accessing matching elements by index
for i in range(len(cs_names)):
    print(cs_names[i], "is", cs_conditions[i])

for i in range(len(pair_cs)):
    print(pair_cs[i], "---", pair_us[i])
```

---

## 🛠️ Non-Functional Requirements

Your code should:

- Be **modular** (use meaningful functions, e.g., input validation, collecting ratings, conditioning phase, optional awareness check, and pure calculation/interpretation functions).
- Be **testable** through unit tests in `tests.py` (runnable via `python tests.py`).
- Follow **good naming and coding conventions**.
- Handle errors properly, including invalid user input.

---

## 💡 Optional: Proposing Your Own Project

By default, all students are assigned the **Evaluative Conditioning Experiment** described above.

If you (or your team) would prefer to build a **different project** (ideally related to psychology or student life), you may do so **only if you submit a short proposal and receive explicit approval from the instructor by Thursday, January 14, 2027 (23:59)** *(one week before the first presentation date)*.

Your proposal (5 short bullet points) must state:
1. **Title & Goal** of the program.
2. **User Inputs & Validation rules** (`try/except` + valid ranges/checks).
3. **Processing & Outputs** (what calculations or logic the program performs and displays).
4. **Pure Function(s) to Unit Test** in `tests.py`.
5. **Team Members** (if working in a team).

Any approved custom project must use the same repository structure (`app.py` + `tests.py`), meet the same technical requirements (collections, loops, conditionals, `try/except`, modular pure functions, and unit tests), and will be evaluated using the exact same **9-point grading criteria** below. If no custom proposal is approved by the deadline, you must complete the standard Evaluative Conditioning project.

---

## 📝 Grading Criteria (Total: 9 points)

A minimum of **4 points** is required to pass.

| Criterion | Points |
|---|---|
| Program runs without errors or warnings | 1 |
| Program produces the expected output | 1 |
| Contains at least one meaningful unit test | 1 |
| Correctly implements a requested live modification within 5 minutes | 3 |
| Answers questions about own code correctly (1 point/question, max 1 minute/answer) | 3 |

*(When working in a team, the live modification and code questions are evaluated **individually** for each team member.)*

### Logistics & Submission Requirements
- **Team Size:** Individual or teams of **1–3 members**.
- **Presentation Dates (Choose ONLY ONE):**
  - **Thursday, January 21, 2027** — Last lab session before the exam session
  - **Monday, February 8, 2027** — Exam session
- **Sign-Up Deadline:** Register your team and chosen presentation date by **Thursday, January 14, 2027 (23:59)**.
- **AI Disclosure Form:** Every student/team must complete and submit the **AI Disclosure Form** alongside the project.

---

## 🧪 Example Input

```text
--- Phase 1: Pre-Test Liking (1-7) ---
How much do you like "Liren"? (1-7): 4
How much do you like "Mavek"? (1-7): 5
How much do you like "Soren"? (1-7): 3
How much do you like "Talok"? (1-7): 4

--- Phase 2: Conditioning ---
Trial 1/8: Liren --- joy
Press Enter to continue...

Trial 2/8: Mavek --- pain
Press Enter to continue...

Trial 3/8: Soren --- love
Press Enter to continue...

Trial 4/8: Talok --- fear
Press Enter to continue...

Trial 5/8: Mavek --- anger
Press Enter to continue...

Trial 6/8: Liren --- peace
Press Enter to continue...

Trial 7/8: Talok --- grief
Press Enter to continue...

Trial 8/8: Soren --- smile
Press Enter to continue...

--- Phase 3: Post-Test Liking (1-7) ---
How much do you like "Liren"? (1-7): 6
How much do you like "Mavek"? (1-7): 3
How much do you like "Soren"? (1-7): 5
How much do you like "Talok"? (1-7): 3

--- Phase 4 (Optional): Contingency Awareness Check ---
Was "Liren" paired with positive (1) or negative (2) words? 1
Was "Mavek" paired with positive (1) or negative (2) words? 2
Was "Soren" paired with positive (1) or negative (2) words? 1
Was "Talok" paired with positive (1) or negative (2) words? 2
```

---

## 🧾 Example Output

```text
=== Experiment Results ===
Liren (positive): Pre = 4, Post = 6 | Change = +2
Mavek (negative): Pre = 5, Post = 3 | Change = -2
Soren (positive): Pre = 3, Post = 5 | Change = +2
Talok (negative): Pre = 4, Post = 3 | Change = -1

Positive CS mean change: +2.00
Negative CS mean change: -1.50
Global EC Effect (Pos - Neg): +3.50 → Strong
Awareness Check (optional): 4/4 correct (100%) → Passed
```
