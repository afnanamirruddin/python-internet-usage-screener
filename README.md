# Internet usage screener

[![tests](https://github.com/afnanamirruddin/python-internet-usage-screener/actions/workflows/tests.yml/badge.svg)](https://github.com/afnanamirruddin/python-internet-usage-screener/actions/workflows/tests.yml)
[![Open internet_usage_screener.ipynb in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/afnanamirruddin/python-internet-usage-screener/blob/main/internet_usage_screener.ipynb)

A selection exercise built around a short screening quiz. The user enters their daily minutes online. Below two hours the program says to keep it up; at two hours or more it asks five yes/no questions and gives one of two verdicts depending on how many answers are yes.

## Rules

| Hours online (minutes / 60) | Yes answers | Message |
|---|---|---|
| below 2 | | Keep up the good habit |
| 2 or more | 3 to 5 | You are an INTERNET ADDICT |
| 2 or more | 0 to 2 | Control your Internet usage. You might become an ADDICT |

The five questions ask whether the user stays online longer than intended, hears complaints from others, says "just a few more minutes", fails to cut down, and hides their time online.

## Sample run

```text
Enter number of minutes spent over the internet: 150
You might be addicted to the Net
Do you stay online longer than you intended? Y/N Y
Do you hear other people in your life complain about how much time you spend online? Y/N Y
Do you say or think, "Just a few more minutes" when online? Y/N n
Do you try and fail to cut down on how much time you spend online? Y/N y
Do you hide how long you've been online? Y/N N
You are an INTERNET ADDICT
```

## Design

```mermaid
flowchart TD
    A[Read minutes] --> B[hours = minutes / 60]
    B --> C{hours >= 2?}
    C -- no --> D[Keep up the good habit]
    C -- yes --> E[Ask 5 Y/N questions, count Y]
    E --> F{count >= 3?}
    F -- yes --> G[INTERNET ADDICT]
    F -- no --> H[Control your Internet usage]
```

## Test cases

| ID | Input | Expected |
|---|---|---|
| IU-01 | 90 minutes | Keep up the good habit, no questions |
| IU-02 | 119 minutes | Keep up the good habit (just under 2 h) |
| IU-03 | 120 minutes, Y Y Y N N | INTERNET ADDICT (2 h edge, 3 yes) |
| IU-04 | 120 minutes, Y Y N N N | Control your Internet usage |
| IU-05 | 200 minutes, y y y n n | lowercase counts: INTERNET ADDICT |

## Limitations

- Non-numeric minutes raise `ValueError`.
- This is a teaching example, not a medical or psychological tool.

## Run it

**In the browser:** click the Colab badge above, then run the code cell and answer the prompts.

**On your computer** (Python 3.8 or later):

```bash
pip install notebook
jupyter notebook internet_usage_screener.ipynb
```

Open `internet_usage_screener.ipynb`, run the code cell and type your answers when asked.

## Tests

The tests run each notebook's code with scripted keyboard input and check what it prints.

```bash
pip install -r requirements-dev.txt
pytest -q
```

GitHub Actions runs the same tests on every push.

## License

© Afnan Amirruddin. All rights reserved. Shared for viewing and learning.
