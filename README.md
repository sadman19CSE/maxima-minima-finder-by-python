# 📈 Maxima & Minima Finder

A Python and Streamlit based web application that numerically detects **Local Maxima** and **Local Minima** of any mathematical function using the **Finite Difference Method**.

---

## ✨ Features

- User-defined mathematical function input
- Numerical differentiation using finite differences
- Automatic detection of local maxima
- Automatic detection of local minima
- Interactive function graph
- Result table
- Simple and user-friendly interface
- Supports polynomial, trigonometric, exponential and logarithmic functions

---

## 🧮 Numerical Method

This project approximates the first derivative using the **Central Difference Formula**

\[
f'(x) \approx \frac{f(x+h)-f(x-h)}{2h}
\]

The derivative sign is analyzed to determine turning points.

| Sign Change | Result |
|-------------|---------|
| + → − | Local Maximum |
| − → + | Local Minimum |

---

## 🛠 Technologies Used

- Python 3.14
- Streamlit
- SymPy
- Plotly

---

## 📂 Project Structure

```
Maxima_Minima/
│
├── app.py
├── maxima_minima.py
├── requirements.txt
├── README.md
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/your-username/Maxima-Minima.git
```

Move to project folder

```bash
cd Maxima-Minima
```

Install required packages

```bash
pip install -r requirements.txt
```

Run the application

```bash
python -m streamlit run app.py
```

---

## 📖 How to Use

1. Enter a mathematical function.

Example

```
x**3-3*x+1
```

2. Enter

- Start value
- End value
- Step size

3. Click

```
Find Maxima & Minima
```

The application will display

- Function graph
- Local Maximum
- Local Minimum
- Numerical derivative table

---

## 📊 Example

Function

```
f(x)=x³−3x+1
```

Output

```
Maximum

x = -0.5
f(x)=2.375

Minimum

x = 1.0
f(x)=-1.0
```

---

## 🎯 Applications

- Numerical Methods
- Engineering Mathematics
- Scientific Computing
- Optimization Problems
- Educational Demonstration

---

## 👨‍💻 Developed By

**S.M. Sadman Zahan**

Department of Computer Science & Engineering (CSE)

---

## 📄 License

This project was developed for academic purposes.
