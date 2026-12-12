<p align="center">
  <img src="assets/banner.svg" alt="Team Cyber-Phoenix Banner" width="100%" />
</p>

<p align="center">
  <a href="https://cyber-phoenix.adaptionlabs.app/">
    <img src="https://img.shields.io/badge/LIVE_DEMO-OPEN_CYBER--PHOENIX-2563EB?style=for-the-badge" alt="Live Demo" />
  </a>
  <img src="https://img.shields.io/badge/STATUS-PROTOTYPE-EA580C?style=for-the-badge" alt="Status Prototype" />
  <img src="https://img.shields.io/badge/LICENSE-MIT-7C3AED?style=for-the-badge" alt="MIT License" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-scripts-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Web-React_%2F_TypeScript_%2F_Vite-E34F26?style=flat-square" alt="Web Stack" />
  <img src="https://img.shields.io/badge/Built_with-Adaption_Labs-4F46E5?style=flat-square" alt="Built with Adaption" />
  <img src="https://img.shields.io/badge/Made_for-India-16A34A?style=flat-square" alt="Made for India" />
</p>

---

## Overview

**Cyber-Phoenix** is an AI recruitment-safety assistant built to protect college students and early-career job seekers from fraudulent internships, fake MNC off-campus drives, UPI registration-fee traps, and WhatsApp/Telegram task scams.

Paste any job description, recruiter email, or chat message into the **Investigation Console** to get:
- **Risk Score (`0–100`) & Verdict:** Instant classification (`Legitimate`, `Suspicious`, or `Fraudulent`) paired with a visual risk gauge.
- **Red Flags & Legitimacy Signals:** Exact clues extracted from the posting (upfront UPI fee demands, free-email recruiter domains, unrealistic daily payouts, or verified corporate hiring steps).
- **Deeper Review & Exportable Reports:** One-click deeper analysis, clipboard report copy, `.txt` export, and a **Before You Apply — Rulebook** for student verification hygiene.

---

## Model & Dataset Architecture

- **Synthetic Instruction Dataset (`44,000` rows):** Built from `4,000` curated seed recruitment records preprocessed with `pandas` and expanded with `40,000` augmented Indian & global student scam scenarios via **Adaptive Data**.
- **Fine-Tuned Model:** `openai/gpt-oss-20b` fine-tuned via Supervised Fine-Tuning (SFT / LoRA) over `6 epochs` using **AutoScientist** on Adaption Labs.
- **Live Web Interface:** Hosted at **[cyber-phoenix.adaptionlabs.app](https://cyber-phoenix.adaptionlabs.app/)** with 8 built-in risk presets spanning legitimate, ambiguous, and fraudulent scenarios.

---

## Repository Structure

```text
├── assets/          # Custom SVG branding banner
├── scripts/         # Dataset preprocessing & validation script
├── .env.example     # Sample environment variables for Adaption / API access
├── requirements.txt # Python dependencies
└── LICENSE          # MIT License
