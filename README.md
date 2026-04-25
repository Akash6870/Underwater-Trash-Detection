# Underwater Trash Detection System 🌊🚮

An AI-powered application designed to detect and categorize marine pollutants using deep learning and computer vision.

## 📌 Project Overview
The **Underwater Trash Detection System** is a specialized software solution designed to address the growing issue of marine pollution. By utilizing the **YOLOv8** (You Only Look Once) architecture, the system identifies and classifies submerged waste such as plastics, metals, and glass in real-time. This project is particularly focused on helping environmental efforts in water-heavy regions like **Kuttanad**, where manual waste identification is difficult.

---

## 🚀 Key Features
* **Real-time Object Detection:** High-speed processing using YOLOv8 for instant trash identification.
* **Django Web Interface:** A professional dashboard for users to upload footage and view detection results.
* **Automated Classification:** Differentiates between various categories of pollutants.
* **Preprocessing Pipeline:** Optimized for underwater visibility challenges like low light and turbidity.

---

## 🛠️ Technical Stack
| Category | Technology |
| :--- | :--- |
| **Deep Learning** | YOLOv8, PyTorch |
| **Computer Vision** | OpenCV, NumPy |
| **Backend** | Django (Python) |
| **Database** | MySQL / PostgreSQL |
| **Frontend** | HTML5, CSS3, JavaScript |

---

## 📂 Project Structure
```text
├── myapp/              # Core Django application
│   ├── views.py        # Logic for detection and dashboard
│   ├── urls.py         # App-specific routing
│   └── templates/      # User Interface files
├── core_project/       # Main Django settings folder
├── manage.py           # Project management script
└── .gitignore          # Filters out heavy files (venv, .pt models)
