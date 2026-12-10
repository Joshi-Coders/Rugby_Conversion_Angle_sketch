import tkinter as tk
import math

# Canvas dimensions
W, H = 700, 500

# Goalpost position (center of the try line end)
POST_X = 350
POST_Y = 80
POST_HALF_WIDTH = 30

# Try line (horizontal line near bottom)
TRY_LINE_Y = 400
TRY_LINE_X1 = 50
TRY_LINE_X2 = 650

def calc_angle(try_x):
    """Compute the conversion angle at try_x using the tangent subtraction formula."""
    left_post = POST_X - POST_HALF_WIDTH
    right_post = POST_X + POST_HALF_WIDTH

    dy_left = TRY_LINE_Y - POST_Y
    dy_right = TRY_LINE_Y - POST_Y

    dx_left = abs(try_x - left_post)
    dx_right = abs(try_x - right_post)

    # Angles from try position to each post
    angle_left = math.degrees(math.atan2(dy_left, dx_left)) if dx_left != 0 else 90
    angle_right = math.degrees(math.atan2(dy_right, dx_right)) if dx_right != 0 else 90

    # The conversion angle is between the two lines to the posts
    # Using atan formula: tan(θ) = (d * y) / (y² + x*(x+d))
    # where x = distance from nearer post, d = post width, y = depth
    x = try_x
    d = POST_HALF_WIDTH * 2  # post width
    y = TRY_LINE_Y - POST_Y   # depth (vertical distance)
    x1 = abs(x - left_post)
    x2 = abs(x - right_post)

    tan_theta = (d * y) / (y**2 + x1 * x2) if (y**2 + x1 * x2) != 0 else 0
    angle = math.degrees(math.atan(abs(tan_theta)))
    return angle

def draw(try_x):
    canvas.delete("all")

    # --- Background field (green) ---
    canvas.create_rectangle(0, 0, W, H, fill="#3a7d44", outline="")

    # --- Try line ---
    canvas.create_line(TRY_LINE_X1, TRY_LINE_Y, TRY_LINE_X2, TRY_LINE_Y,
                       fill="white", width=4)
    canvas.create_text(TRY_LINE_X1 - 5, TRY_LINE_Y, text="Try Line",
                       anchor="e", fill="white", font=("Arial", 10))

    # --- Goalposts ---
    # Crossbar
    canvas.create_line(POST_X - POST_HALF_WIDTH, POST_Y,
                       POST_X + POST_HALF_WIDTH, POST_Y,
                       fill="yellow", width=4)
    # Left upright
    canvas.create_line(POST_X - POST_HALF_WIDTH, POST_Y,
                       POST_X - POST_HALF_WIDTH, POST_Y - 60,
                       fill="yellow", width=3)
    # Right upright
    canvas.create_line(POST_X + POST_HALF_WIDTH, POST_Y,
                       POST_X + POST_HALF_WIDTH, POST_Y - 60,
                       fill="yellow", width=3)
    # Post base
    canvas.create_line(POST_X, POST_Y, POST_X, POST_Y + 50,
                       fill="yellow", width=4)

    # Post labels
    canvas.create_text(POST_X, POST_Y - 75, text="⚽ Goalposts",
                       fill="yellow", font=("Arial", 10, "bold"))

    # --- Try marker (ball position on try line) ---
    canvas.create_oval(try_x - 8, TRY_LINE_Y - 8,
                       try_x + 8, TRY_LINE_Y + 8,
                       fill="brown", outline="white", width=2)

    # --- Lines from try position to each post ---
    left_post_x = POST_X - POST_HALF_WIDTH
    right_post_x = POST_X + POST_HALF_WIDTH

    canvas.create_line(try_x, TRY_LINE_Y, left_post_x, POST_Y,
                       fill="cyan", width=2, dash=(6, 3))
    canvas.create_line(try_x, TRY_LINE_Y, right_post_x, POST_Y,
                       fill="cyan", width=2, dash=(6, 3))

    # --- Optimal kick line (to center of posts) ---
    canvas.create_line(try_x, TRY_LINE_Y, POST_X, POST_Y,
                       fill="orange", width=2, dash=(4, 4))

    # --- Angle label ---
    angle = calc_angle(try_x)
    canvas.create_rectangle(20, 20, 280, 65, fill="#000000aa", outline="white")
    canvas.create_text(150, 42, text=f"Conversion Angle: {angle:.2f}°",
                       fill="white", font=("Arial", 14, "bold"))

    # --- Try X position label ---
    canvas.create_text(try_x, TRY_LINE_Y + 22,
                       text=f"x={try_x}", fill="white", font=("Arial", 9))

def on_slider(val):
    draw(int(float(val)))

# --- Tkinter setup ---
root = tk.Tk()
root.title("Rugby Conversion Angle Sketch")
root.resizable(False, False)

canvas = tk.Canvas(root, width=W, height=H, bg="#3a7d44", highlightthickness=0)
canvas.pack()

# Slider
slider_frame = tk.Frame(root, bg="#1a1a2e")
slider_frame.pack(fill="x")

tk.Label(slider_frame, text="Move Try Location →", bg="#1a1a2e",
         fg="white", font=("Arial", 11)).pack(side="left", padx=10, pady=6)

slider = tk.Scale(slider_frame, from_=TRY_LINE_X1 + 10, to=TRY_LINE_X2 - 10,
                  orient="horizontal", command=on_slider,
                  bg="#1a1a2e", fg="white", troughcolor="#3a7d44",
                  highlightthickness=0, length=500)
slider.set(POST_X)  # Start directly below posts
slider.pack(side="left", padx=5, pady=4)

# Initial draw
draw(POST_X)

root.mainloop()
