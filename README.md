\# 🤖 BOOT — Fasah Appointment Slots Checker



<p align="center">

&#x20; <img src="https://capsule-render.vercel.app/api?type=waving\&color=0:141E30,50:243B55,100:4776E6\&height=220\&section=header\&text=BOOT\&fontSize=75\&fontColor=ffffff\&animation=fadeIn\&fontAlignY=38\&desc=Python%20Appointment%20Availability%20Checker\&descAlignY=60\&descSize=17" width="100%" />

</p>



<p align="center">

&#x20; <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge\&logo=python\&logoColor=white" />

&#x20; <img src="https://img.shields.io/badge/HTTP-Requests-2C5364?style=for-the-badge\&logo=fastapi\&logoColor=white" />

&#x20; <img src="https://img.shields.io/badge/API-Integration-203A43?style=for-the-badge" />

&#x20; <img src="https://img.shields.io/badge/Status-Development-orange?style=for-the-badge" />

</p>



<p align="center">

&#x20; <b>A lightweight Python tool for checking appointment availability through an authorized API.</b>

</p>



\---



\## 🚀 About The Project



\*\*BOOT\*\* is a Python-based appointment availability checker designed to query an API and report available appointment slots.



The application reads authorized access tokens from a local configuration file, checks availability, and displays the results in the terminal.



It is designed as a simple modular project using Python and the Requests library.



\## ✨ Features



\- 🔑 Token-based API authentication.

\- 🔍 Appointment availability checking.

\- 📅 Displays up to five available slots per account.

\- 👥 Supports multiple locally configured accounts.

\- ⏱️ Configurable delay between account checks.

\- 📊 Clear terminal status messages.

\- ⚠️ Basic request error handling.



\## 🧰 Built With



<p align="center">

&#x20; <img src="https://skillicons.dev/icons?i=python,vscode,git,github" />

</p>



| Technology | Purpose |

|---|---|

| Python | Application logic |

| Requests | HTTP API communication |

| JSON | API response handling |

| Time | Delay management |



\## 🏗️ Project Architecture



```mermaid

flowchart TD

&#x20;   A\["🚀 Start Application"] --> B\["📄 Load Local Tokens"]

&#x20;   B --> C\["👤 Select Account"]

&#x20;   C --> D\["🔐 Prepare API Request"]

&#x20;   D --> E\["🌐 Send HTTP GET Request"]

&#x20;   E --> F{"API Response"}

&#x20;   F -->|Available| G\["📅 Display Appointment Slots"]

&#x20;   F -->|Empty| H\["⏸️ Display No Availability"]

&#x20;   F -->|Error| I\["⚠️ Display Error"]

&#x20;   G --> J\["⏱️ Wait Before Next Account"]

&#x20;   H --> J

&#x20;   I --> J

&#x20;   J --> K{"More Accounts?"}

&#x20;   K -->|Yes| C

&#x20;   K -->|No| L\["✅ Finish"]

```



\## 📂 Project Structure



```text

BOOT/

│

├── bot.py          # API request and availability checking

├── run\_bot.py      # Main application and account processing

├── accounts.txt    # Local access tokens (never upload)

├── .gitignore      # Excludes sensitive files

└── README.md       # Project documentation

```



\## ⚙️ Installation



\### 1. Clone the Repository



```bash

git clone https://github.com/osaad8256-sketch/BOOT.git

```



\### 2. Open the Project Directory



```bash

cd BOOT

```



\### 3. Install Dependencies



```bash

pip install requests

```



\### 4. Configure Your Local Tokens



Create a local `accounts.txt` file and add one authorized token per line.



\*\*Example format — use placeholder values only:\*\*



```text

YOUR\_AUTHORIZED\_TOKEN\_1

YOUR\_AUTHORIZED\_TOKEN\_2

```



Never publish real tokens, passwords, or account credentials.



\### 5. Configure the API



Review the API URL in `run\_bot.py` and configure an official endpoint that you are authorized to access.



\### 6. Run the Application



```bash

python run\_bot.py

```



\## 🔄 How It Works



1\. The application loads the locally stored tokens.

2\. Each token is used to make an authenticated API request.

3\. The response is checked for appointment availability.

4\. Up to five returned slots are displayed.

5\. The application waits before processing the next account.



\## 🔐 Security \& Responsible Use



\- Keep all access tokens private.

\- Never commit `accounts.txt` to GitHub.

\- Use only accounts you are authorized to access.

\- Use official and permitted API endpoints.

\- Respect service terms, rate limits, and access restrictions.

\- This project checks availability; it does not automatically book appointments.



\## 📸 Screenshots



Screenshots of terminal execution and API responses can be added here.



| Application | API Results |

|---|---|

| Add terminal screenshot | Add response screenshot |



\## 🔮 Future Improvements



\- \[ ] Configuration through environment variables.

\- \[ ] Structured logging.

\- \[ ] Better API response validation.

\- \[ ] Configurable request intervals.

\- \[ ] Unit tests.

\- \[ ] Optional desktop interface.



\## 👨‍💻 Developer



<p align="center">

&#x20; <img src="https://github.com/osaad8256-sketch.png" width="120" />

</p>



<h3 align="center">Osama</h3>



<p align="center">Cyber Security Student | Python Developer</p>



<p align="center">

&#x20; <a href="https://github.com/osaad8256-sketch">

&#x20;   <img src="https://img.shields.io/badge/GitHub-osaad8256--sketch-181717?style=for-the-badge\&logo=github" />

&#x20; </a>

</p>



\---



<p align="center">

&#x20; <b>🤖 BOOT — Built with Python.</b>

</p>



<p align="center">

&#x20; <img src="https://capsule-render.vercel.app/api?type=waving\&color=0:141E30,50:243B55,100:4776E6\&height=110\&section=footer" width="100%" />

</p>
