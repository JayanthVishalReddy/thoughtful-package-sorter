# 📦 Thoughtful Package Sorter

This utility simulates Thoughtful’s robotic arm decision system for dispatching packages into the correct stack (**STANDARD**, **SPECIAL**, or **REJECTED**) based on their **dimensions** and **mass**.

---

## 📐 Rules

- **Bulky**:  
  - Volume `>= 1,000,000 cm³` (Width × Height × Length), **or**  
  - Any dimension `>= 150 cm`.

- **Heavy**:  
  - Mass `>= 20 kg`.

- **Dispatch Stacks**:
  - `STANDARD` → Neither bulky nor heavy  
  - `SPECIAL` → Either bulky **or** heavy (but not both)  
  - `REJECTED` → Both bulky **and** heavy  

---

## ⚙️ Implementation

- Language: **Python 3**  
- Core function:  

```python
def sort(width: float, height: float, length: float, mass: float) -> str:
    """Return 'STANDARD', 'SPECIAL', or 'REJECTED'."""
```

- Uses a **ternary operator** (as required).  
- Includes **self-tests** for validation.  

---

## ▶️ How to Run

### Option 1: Interactive Mode

```bash
$ python sort_packages.py
Enter width height length mass (space-separated): 100 100 100 2
SPECIAL
```

### Option 2: Run Built-in Tests

```bash
$ python sort_packages.py test
✅ Basic self-tests passed.
```

---

## 🧪 Examples

| Width | Height | Length | Mass (kg) | Result    |
|-------|--------|--------|-----------|-----------|
| 10    | 10     | 10     | 2         | STANDARD  |
| 100   | 100    | 100    | 2         | SPECIAL   |
| 151   | 1      | 1      | 1         | SPECIAL   |
| 10    | 10     | 10     | 20        | SPECIAL   |
| 150   | 150    | 150    | 20        | REJECTED  |

---

## 📝 Submission

- Upload `sort_packages.py` and this `README.md` into a public GitHub repo **or** paste into [Replit](https://replit.com).  
- Reviewer can run directly without setup.  
