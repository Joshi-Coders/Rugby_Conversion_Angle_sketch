# 🏉 Rugby Conversion Angle Sketch

A minimal Python Tkinter desktop app that visualises the **conversion kick angle** in rugby as a try-scoring position moves along the try line.

---

## 📐 What It Does

| Feature | Description |
|---|---|
| **Green canvas** | Simplified top-down rugby field view |
| **Yellow goalposts** | Fixed at the centre-top of the canvas |
| **White try line** | Horizontal line near the bottom |
| **Brown ball marker** | Draggable try position on the try line |
| **Cyan dashed lines** | Lines from the try position to each goalpost |
| **Orange dashed line** | Optimal kick direction (to post centre) |
| **Angle label** | Live-calculated conversion angle in degrees |
| **Slider** | Move the try location left/right along the try line |

---

## 🧮 Angle Formula

The conversion angle **θ** is computed using the arctangent subtraction formula:

```
tan(θ) = (d · y) / (y² + x₁ · x₂)
```

Where:
- `d` = width between the two goalposts
- `y` = perpendicular distance from try line to crossbar
- `x₁`, `x₂` = distances from try position to each post

---

## 🚀 How to Run

### Requirements
- Python 3.x (Tkinter is included in the standard library)

### Run
```bash
python rugby_conversion.py
```

---

## 📁 File Structure

```
Rugby_Conversion_Angle_sketch/
├── rugby_conversion.py   # Main script (single file)
└── README.md             # This file
```

---

## 🖥️ Screenshot

> Run the app and drag the slider to see the angle update live!

---

## 💡 Key Insight

The **best kicking position** is not always straight in front — moving further out at an angle can sometimes *increase* the conversion angle, which is why rugby players often kick from a point back along the touchline rather than directly in front.

---

*Built with Python + Tkinter. No external dependencies.*
