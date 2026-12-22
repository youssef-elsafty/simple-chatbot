
# 🤖 Simple Chatbot

[![tests](https://github.com/youssef-elsafty/simple-chatbot/actions/workflows/tests.yml/badge.svg)](https://github.com/youssef-elsafty/simple-chatbot/actions/workflows/tests.yml)

Welcome to the **Simple Chatbot** project! It is a small rule-based chatbot in Python that matches your question with the closest one it knows, and learns new answers from you.

---

## ⚙️ Features

- **Desktop chat window** built with Tkinter
- **Fuzzy matching**: finds the closest known question, so small typos still work
- **Learns new answers**: when it does not know a question, it asks you for the answer and saves it
- **Simple storage**: questions and answers live in `knowledge_base.json`

---

## 🛠️ Technologies Used

- **Language**: Python 3.10 or newer
- **Libraries**: only the standard library (`tkinter`, `difflib`, `json`)

---

## 📥 Run it

```bash
git clone https://github.com/youssef-elsafty/simple-chatbot.git
cd simple-chatbot
python gui.py
```

On Linux you may need to install Tkinter first: `sudo apt install python3-tk`.

Type a question and press Enter. Type `quit` to close the window.

## 🧪 Tests

```bash
python -m unittest
```

---

## 🚀 Future Enhancements

- Implement **Machine Learning** techniques to improve accuracy and adaptability.
- Add a **database** to store conversation history and use for advanced responses.
- Integrate with **messaging platforms** for better accessibility (e.g., Slack, Telegram).

---

## 🤝 Contributing

Contributions are more than welcome! Feel free to fork this repository, make your modifications, and submit a **pull request**.

---

## 📜 License

This project is licensed under the **MIT License**.

---

## 👥 Team

This was a team project by:

- Youssef Elsafty ([@youssef-elsafty](https://github.com/youssef-elsafty))
- Abdelrahman Sami ([@abdelrahman-abozarifa04](https://github.com/abdelrahman-abozarifa04))
- Ahmed Elshafei
- Abdelrahman Ahmed ([@Abdelrahman5ames](https://github.com/Abdelrahman5ames))

## 📬 Contact

For any questions, suggestions, or issues, feel free to reach out to [as0144549@gmail.com](mailto:as0144549@gmail.com).

Thank you for your interest in the **Simple Chatbot** project! We hope it provides a solid foundation for exploring and developing chatbots!


