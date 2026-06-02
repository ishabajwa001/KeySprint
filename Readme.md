# ⌨️ Key Sprint — Typing Speed & Accuracy Tester

> Test your typing speed and accuracy with fun, varied prompts — from programmer jokes to motivational quotes!

---

## 📸 Screenshots

### 🏠 Home Screen
![Home Screen](Images/home.png)

### ✍️ Test in Progress
![Test in Progress](Images/typing.png)

### 📊 Results Screen
![Results Screen](Images/Results.png)

---

## 🚀 Features

- 🎲 **Random text prompts** — funny quotes, programmer jokes, motivational sayings, and more
- ⏱️ **Live timer** — starts the moment you begin the test
- 📈 **WPM calculation** — words per minute tracked accurately
- 🎯 **Accuracy score** — character-by-character comparison
- 💬 **Performance feedback** — personalized message based on your speed and accuracy
- 🔄 **Reset anytime** — start a fresh test with one click

---

## 🛠️ Requirements

- Python 3.x
- [`graphics.py`](https://mcsp.wartburg.edu/zelle/python/) — John Zelle's graphics library

Install the graphics library:

```bash
pip install graphics.py
```

---

## ▶️ How to Run

```bash
python typing_test.py
```

---

## 🎮 How to Use

1. Click **START TEST** — a random prompt appears in green
2. Type the text in the input box as fast and accurately as you can
3. Click **CHECK RESULT** when done
4. View your **WPM**, **accuracy**, and **performance rating**
5. Click **RESET** to try again with a clean slate

---

## 📊 Performance Ratings

| WPM | Accuracy | Rating |
|-----|----------|--------|
| ≥ 60 | ≥ 90% | 🏆 Typing Master! |
| ≥ 60 | ≥ 80% | 🥇 Typing Pro! |
| ≥ 60 | < 70% | ⚡ Super fast — work on accuracy |
| ≥ 40 | ≥ 90% | 🌟 Great progress! |
| ≥ 40 | ≥ 80% | 👍 Decent speed & accuracy |
| ≥ 20 | ≥ 90% | 🎯 Accurate — work on speed |
| < 20 | any | 💪 Keep practicing! |

---

## 📁 Project Structure

```
key-sprint/
├── typing_test.py        # Main application file
├── README.md 
├── Images        
    ├── home.png
    ├── typing.png
    └── results.png
```

---

## 🤝 Contributing

Pull requests are welcome! Feel free to:
- Add new text prompts to the list
- Improve the UI layout
- Add new features like a leaderboard or difficulty levels

---

*Built By Isha Javed*