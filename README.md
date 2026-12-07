<!-- Save as README.md in a PUBLIC repo named exactly: TheDarkKnight2508/TheDarkKnight2508
     Also upload assets/banner.svg to the same repo (main branch). -->

<div align="center">

<img src="https://raw.githubusercontent.com/TheDarkKnight2508/TheDarkKnight2508/main/assets/banner.svg" alt="Atharva Agarwal" width="100%"/>

<a href="https://github.com/TheDarkKnight2508">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1100&color=00F0FF&background=00000000&center=true&vCenter=true&width=760&lines=%3E+Research+Intern+%40+Samsung+%26+DRDO+alum;%3E+Building+things+that+see%2C+sense+and+move;%3E+Side+quest%3A+a+rocket+that+lands+itself+%F0%9F%9A%80;%3E+git+commit+-m+%22fix%3A+rocket+now+lands%22" alt="typing" />
</a>

<br/>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Atharva_Agarwal-00f0ff?style=for-the-badge&logo=linkedin&logoColor=00f0ff&labelColor=0b0014)](https://www.linkedin.com/in/atharva-agarwal-9480a0281/)
[![Email](https://img.shields.io/badge/Email-atharvaagarwal617@gmail.com-ff2a6d?style=for-the-badge&logo=gmail&logoColor=ff2a6d&labelColor=0b0014)](mailto:atharvaagarwal617@gmail.com)
![Views](https://komarev.com/ghpvc/?username=TheDarkKnight2508&label=Visitors&color=f5d300&labelColor=0b0014&style=for-the-badge)

</div>

---

## `> whoami`

```python
class Atharva(Engineer):
    handle   = "TheDarkKnight2508"
    base     = "Bengaluru, India"
    school   = "RVCE, B.E. Information Science (CGPA 8.95)"
    focus    = ["computer vision", "edge AI", "state estimation", "embedded"]
    patent   = "GuardianGo, AI medical wearable (App. No. 202541086313)"
    papers   = 4  # ICSE 2025

    def solve(self, problem):
        while not problem.solved:
            self.build(); self.test(); self.debug()
        return self.ship()
```

---

## `> git status`

```diff
+ Samsung Research     vision models + efficient on-device inference
+ TVC Rocket           STM32 flight control, gimballed solid motor, propulsive landing
+ Sports x AI          computer vision + GNNs for tennis & football analytics
+ RVCE                 Placement Coordinator (ISE) + Head of Data-Driven Analysis, Team dhRuVa
```

---

## `> ls projects/`

| Project | What it does | Stack |
|---|---|---|
| **GuardianGo** 🩺 | AI medical wearable platform: causal-chain model predicting health outcomes from sleep, medication adherence and steps, plus a threaded medical-history database. **Patent filed.** | `Python` `Flask` `Gemini API` `MongoDB` |
| **TVC Reusable Rocket** 🚀 | Solid-motor demonstrator with thrust vector control and propulsive landing. Custom fiberglass body, 3D-printed nosecone, landing legs. | `STM32` `C/C++` `PID` `SolidWorks` |
| **Water-Quality & Trash-Collection Robot** 🌊 | Solar-assisted surface robot: on-device trash detection (88-92% acc.), A* planning, PID conveyor pickup, plus geotagged water-quality sensing and anomaly flagging. | `Python` `TensorFlow` `OpenCV` `ROS` `Arduino` |
| **Violence Detection** 👁️ | Deep learning on 2000+ videos, 97% accuracy, real-time multi-camera streams. | `TensorFlow` `OpenCV` |
| [**Churn Prediction API**](https://github.com/TheDarkKnight2508/churn-prediction-api) 📈 | XGBoost model (0.846 ROC-AUC) with a threshold tuned for 72% recall, behind a validated FastAPI endpoint. Dockerized, CI-tested, [live](https://churn-prediction-api-5jzb.onrender.com/docs). | `Python` `FastAPI` `XGBoost` `Docker` |

<details>
<summary><b>⚡ Try the churn API live</b></summary>

```bash
curl -X POST https://churn-prediction-api-5jzb.onrender.com/predict \
  -H "Content-Type: application/json" \
  -d '{"gender":"Female","SeniorCitizen":0,"Partner":"Yes","Dependents":"No","tenure":1,
       "PhoneService":"No","MultipleLines":"No phone service","InternetService":"DSL",
       "OnlineSecurity":"No","OnlineBackup":"Yes","DeviceProtection":"No","TechSupport":"No",
       "StreamingTV":"No","StreamingMovies":"No","Contract":"Month-to-month",
       "PaperlessBilling":"Yes","PaymentMethod":"Electronic check",
       "MonthlyCharges":29.85,"TotalCharges":29.85}'
```

The free-tier instance sleeps when idle, so the first call can be slow.
</details>

<details>
<summary><b>📚 Smaller builds</b></summary>

- **Medical DBMS with Doctor Recommendation:** generative AI suggests specialists from symptoms and location. `Python` `Flask` `Gemini API` `MongoDB`
- **E-Commerce Platform:** MERN app for hardware/software products with a custom-services inquiry flow. `MongoDB` `Express` `React` `Node.js`
</details>

---

## `> git log`

```console
$ git log --oneline --graph
* 7c1e9a2 (HEAD -> main) Samsung Research: vision models for edge inference     Jul 2026
* 5b3d0f8 DRDO: AI alternative to the EKF for fighter-jet state estimation      Mar 2026
* a92c4e1 ICSE 2025: 4 papers on sports CV + GNNs                               Oct 2025
* 3e8f7b6 GuardianGo: AI medical wearable, patent filed                         2025
* d41a09c Samsung PRISM: face enhancement + super-resolution                    May 2025
* 8f2b5d3 WIRIN Lab: autonomous vehicle navigation + Flask API                  Oct 2024
* 0000001 init: B.E. Information Science & Engineering, RVCE                    Sep 2023
```

<details>
<summary><b>📄 Publications (ICSE 2025, New Delhi, with Varenya Thaker)</b></summary>

1. *LineBot: A Lightweight Computer Vision System for Real-Time Line Calling in Resource-Constrained Tennis Environments*
2. *AI Referee Assistant: Computer Vision System for Automated Micro-Foul Detection in Football*
3. *Proactive Injury Prevention in Football through 3D Pose Estimation and Gradient Boost Classification*
4. *Tactical Intelligence in Football: Formation Matchup Analysis with Graph Neural Networks and Evolutionary Optimization*
</details>

---

## `> cat stack.yaml`

```yaml
languages: [Python, C, C++, Java, Dart]
ml:        [TensorFlow, OpenCV, XGBoost, scikit-learn, Deep Learning, Computer Vision]
backend:   [FastAPI, Flask, Node.js, Express, REST APIs]
frontend:  [React]
data:      [MongoDB, SQL]
embedded:  [STM32, Arduino, ROS, PID Control, Sensor Fusion]
devops:    [Docker, Git, Linux, GitHub Actions]
```

<div align="center">

![Python](https://img.shields.io/badge/Python-0b0014?style=flat-square&logo=python&logoColor=00f0ff)
![C++](https://img.shields.io/badge/C++-0b0014?style=flat-square&logo=cplusplus&logoColor=ff2a6d)
![TensorFlow](https://img.shields.io/badge/TensorFlow-0b0014?style=flat-square&logo=tensorflow&logoColor=f5d300)
![OpenCV](https://img.shields.io/badge/OpenCV-0b0014?style=flat-square&logo=opencv&logoColor=00f0ff)
![FastAPI](https://img.shields.io/badge/FastAPI-0b0014?style=flat-square&logo=fastapi&logoColor=ff2a6d)
![Flask](https://img.shields.io/badge/Flask-0b0014?style=flat-square&logo=flask&logoColor=f5d300)
![React](https://img.shields.io/badge/React-0b0014?style=flat-square&logo=react&logoColor=00f0ff)
![MongoDB](https://img.shields.io/badge/MongoDB-0b0014?style=flat-square&logo=mongodb&logoColor=ff2a6d)
![Docker](https://img.shields.io/badge/Docker-0b0014?style=flat-square&logo=docker&logoColor=f5d300)
![STM32](https://img.shields.io/badge/STM32-0b0014?style=flat-square&logo=stmicroelectronics&logoColor=00f0ff)
![ROS](https://img.shields.io/badge/ROS-0b0014?style=flat-square&logo=ros&logoColor=ff2a6d)
![Linux](https://img.shields.io/badge/Linux-0b0014?style=flat-square&logo=linux&logoColor=f5d300)

</div>

---

## `> ./off_duty.sh`

| | |
|---|---|
| 🎬 **Movies** | *The Secret Life of Walter Mitty*, *Fight Club*, *The Life of Chuck*, *About Time* |
| 📚 **Comics** | DC. *Kingdom Come* is a favorite run |
| 🎮 **Games** | *God of War*, *Sekiro*, *Titanfall 2* |
| 🎧 **Music** | EDM, pop, rock. If it sounds good, it's in the rotation |

---

## `> stats --live`

<div align="center">

<img height="165" src="https://github-readme-stats.vercel.app/api?username=TheDarkKnight2508&show_icons=true&hide_border=true&bg_color=0b0014&title_color=00f0ff&icon_color=ff2a6d&text_color=e6e6ff&ring_color=f5d300" alt="stats"/>
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=TheDarkKnight2508&layout=compact&hide_border=true&bg_color=0b0014&title_color=00f0ff&text_color=e6e6ff" alt="top langs"/>

</div>

---

```bash
$ sudo hire atharva
[sudo] password for recruiter: ********
> Access granted. Let's build something.
```

<div align="center">

**[LinkedIn](https://www.linkedin.com/in/atharva-agarwal-9480a0281/)** · **[Email](mailto:atharvaagarwal617@gmail.com)**

</div>
