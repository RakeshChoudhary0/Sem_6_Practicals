import cv2
import numpy as np
import math

# Output Video Settings (1080x1920 vertical for Reels/TikTok, or 1920x1080 landscape)
OUT_FILE = "ascii_eye_blink.mp4"
FPS = 30
DURATION_SEC = 6
TOTAL_FRAMES = FPS * DURATION_SEC

# ASCII Grid Resolution (Higher = finer detail)
COLS = 140
ROWS = 75

# Character ramp from darkest to brightest
CHARS = " .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"

# Video Canvas Size
CELL_W = 10
CELL_H = 18
IMG_W = COLS * CELL_W
IMG_H = ROWS * CELL_H

def get_blink_amount(frame_idx, fps):
    """
    Returns eyelid openness from 1.0 (fully open) to 0.0 (fully closed).
    Includes two natural, realistic blinks over 6 seconds.
    """
    t = frame_idx / fps
    openness = 1.0
    # Blink timings (center_time, duration)
    blinks = [(1.8, 0.35), (4.2, 0.42)]
    for center, dur in blinks:
        dist = abs(t - center)
        if dist < dur / 2:
            # Smooth cosine ease for natural eyelid motion
            phase = (dist / (dur / 2)) * (math.pi / 2)
            openness = min(openness, math.sin(phase) ** 1.6)
    return max(0.02, openness)

def render_eye_frame(openness, t):
    """
    Procedurally generates a grayscale frame of a detailed eye with eyelashes,
    iris fibers, pupil, catchlight, and dynamic eyelid closure.
    """
    # Normalized coordinate grid (-1 to 1 horizontally)
    y, x = np.mgrid[-1:1:complex(0, ROWS), -1.8:1.8:complex(0, COLS)]
    
    # Subtle micro-gaze movement
    gaze_x = 0.04 * math.sin(t * 1.5)
    gaze_y = 0.02 * math.cos(t * 1.1)

    # Almond eye boundary curves
    eye_width = 1.25
    max_open = 0.58 * openness
    
    # Upper and lower lid curves (parabolic almond shape)
    x_norm = np.clip(x / eye_width, -1.0, 1.0)
    arch = np.cos(x_norm * (math.pi / 2)) ** 1.15
    
    # Upper lid moves down more than lower lid moves up during a blink
    upper_lid = -max_open * arch + (0.18 * (1.0 - openness)) * arch
    lower_lid = (0.45 * (0.35 + 0.65 * openness)) * arch

    # Distance inside the eye opening
    inside_eye = (y > upper_lid) & (y < lower_lid) & (np.abs(x) < eye_width)

    # Base skin shading around the eye
    canvas = np.full((ROWS, COLS), 0.14, dtype=np.float32)

    # Soft eye socket shadow
    socket_dist = np.sqrt((x * 0.75) ** 2 + (y * 1.3) ** 2)
    canvas += 0.12 * np.exp(-socket_dist * 2.2)

    # Eyebrow above the eye
    brow_curve = -0.68 - 0.14 * np.cos((x - 0.1) * 1.4) + 0.18 * (x ** 2)
    brow_mask = (np.abs(y - brow_curve) < 0.085) & (x > -1.35) & (x < 1.35)
    brow_hairs = 0.5 + 0.5 * np.sin((x * 45 + y * 20))
    canvas[brow_mask] = 0.45 + 0.35 * brow_hairs[brow_mask]

    # Sclera (white of the eye) with realistic corner shading
    sclera = 0.88 - 0.28 * ((x / eye_width) ** 2) - 0.15 * (y ** 2)
    # Shadow cast by upper eyelid onto the eyeball
    lid_shadow = np.clip((y - upper_lid) * 5.0, 0.35, 1.0)
    sclera *= lid_shadow

    # Iris & Pupil coordinates
    dx = x - gaze_x
    dy = y - gaze_y
    r = np.sqrt(dx ** 2 + dy ** 2)
    theta = np.arctan2(dy, dx)

    iris_radius = 0.46
    pupil_radius = 0.18

    # Detailed radial iris fibers & limbal ring
    iris_fibers = (
        0.52
        + 0.18 * np.sin(theta * 28 + np.sin(r * 18) * 2.0)
        + 0.12 * np.cos(theta * 52)
        + 0.10 * np.sin(r * 35)
    )
    # Darker outer limbal ring
    limbal = np.clip((iris_radius - r) * 14.0, 0.25, 1.0)
    iris_val = iris_fibers * limbal * lid_shadow

    # Compose eyeball
    eyeball = sclera.copy()
    iris_mask = r < iris_radius
    eyeball[iris_mask] = iris_val[iris_mask]

    # Deep black pupil
    pupil_mask = r < pupil_radius
    eyeball[pupil_mask] = 0.04

    # Bright studio catchlight reflection on pupil/iris edge
    catchlight_1 = ((dx + 0.11) ** 2 + (dy + 0.11) ** 2) < 0.0045
    catchlight_2 = ((dx - 0.14) ** 2 + (dy - 0.09) ** 2) < 0.0015
    eyeball[catchlight_1 | catchlight_2] = 1.0

    # Apply eyeball inside the open lid boundary
    canvas[inside_eye] = eyeball[inside_eye]

    # Eyelid crease (double eyelid fold)
    crease_y = upper_lid - 0.11 * arch
    crease_mask = (np.abs(y - crease_y) < 0.022) & (np.abs(x) < eye_width * 0.92)
    canvas[crease_mask] = np.maximum(canvas[crease_mask], 0.55)

    # Upper & Lower Eyelash line
    upper_lash_line = (np.abs(y - upper_lid) < 0.028) & (np.abs(x) < eye_width)
    lower_lash_line = (np.abs(y - lower_lid) < 0.020) & (np.abs(x) < eye_width * 0.95)
    canvas[upper_lash_line] = 0.95
    canvas[lower_lash_line] = 0.72

    # Sweeping individual upper eyelashes
    for i in range(-22, 23):
        lx = (i / 23.0) * (eye_width * 0.94)
        base_y = -max_open * (math.cos((lx / eye_width) * (math.pi / 2)) ** 1.15) + (0.18 * (1.0 - openness))
        lash_len = 0.16 + 0.08 * abs(lx)
        curl = 0.25 * lx
        for step in np.linspace(0, 1, 12):
            px = lx + curl * (step ** 1.5)
            # Lashes point downward when eye closes, upward when open
            direction = -1.0 if openness > 0.35 else 0.7
            py = base_y + direction * lash_len * step * (0.4 + 0.6 * abs(openness - 0.35))
            c = int((px + 1.8) / 3.6 * (COLS - 1))
            r_idx = int((py + 1.0) / 2.0 * (ROWS - 1))
            if 0 <= r_idx < ROWS and 0 <= c < COLS:
                canvas[r_idx, c] = max(canvas[r_idx, c], 0.92 - 0.3 * step)

    return np.clip(canvas, 0.0, 1.0)

def grid_to_video_frame(intensity_grid):
    """Renders the character grid onto an HD image frame with subtle neon/glow tint."""
    frame = np.zeros((IMG_H, IMG_W, 3), dtype=np.uint8)
    num_chars = len(CHARS)

    for r in range(ROWS):
        y_px = (r + 1) * CELL_H - 4
        for c in range(COLS):
            val = intensity_grid[r, c]
            if val < 0.08:
                continue
            char_idx = int(val * (num_chars - 1))
            ch = CHARS[char_idx]
            if ch == " ":
                continue

            x_px = c * CELL_W
            # Crisp white-cyan terminal aesthetic (BGR format)
            b = int(min(255, val * 255))
            g = int(min(255, val * 245))
            red = int(min(255, val * 225))

            cv2.putText(
                frame,
                ch,
                (x_px, y_px),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.42,
                (b, g, red),
                1,
                cv2.LINE_AA,
            )
    return frame

def main():
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(OUT_FILE, fourcc, FPS, (IMG_W, IMG_H))

    print(f"Rendering {TOTAL_FRAMES} frames to {OUT_FILE}...")
    for f in range(TOTAL_FRAMES):
        t = f / FPS
        openness = get_blink_amount(f, FPS)
        grid = render_eye_frame(openness, t)
        img = grid_to_video_frame(grid)
        writer.write(img)

    writer.release()
    print("Done! Video saved as:", OUT_FILE)

if __name__ == "__main__":
    main()
