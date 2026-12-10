import csv
import re
import time
from datetime import datetime
import serial

PORT = "/dev/cu.usbmodem1101"
BAUD = 115200

# Adjust min/max if your transmitter endpoints differ (e.g., 1010..1936)
PWM_MIN = 1000
PWM_MAX = 2000
PWM_CENTER = 1500
DEADBAND_US = 15

LOG_CSV = False  # Set True to save samples to flysky_log.csv

LINE_PATTERN = re.compile(
    r"BLE:(\d+)\s+PWM:(\d+),(\d+),(\d+),(\d+)"
)


def normalize_centered(pwm: int) -> float:
    clamped = max(PWM_MIN, min(PWM_MAX, pwm))
    if abs(clamped - PWM_CENTER) <= DEADBAND_US:
        return 0.0
    if clamped > PWM_CENTER:
        return round((clamped - PWM_CENTER) / (PWM_MAX - PWM_CENTER), 3)
    return round((clamped - PWM_CENTER) / (PWM_CENTER - PWM_MIN), 3)


def normalize_throttle(pwm: int) -> float:
    clamped = max(PWM_MIN, min(PWM_MAX, pwm))
    return round((clamped - PWM_MIN) / (PWM_MAX - PWM_MIN), 3)


def main() -> None:
    print(f"Connecting to {PORT} at {BAUD} baud... (Ctrl+C to stop)")
    csv_file = None
    writer = None

    if LOG_CSV:
        filename = f"flysky_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        csv_file = open(filename, "w", newline="", encoding="utf-8")
        writer = csv.writer(csv_file)
        writer.writerow(["timestamp", "ble", "roll_us", "pitch_us", "throttle_us", "yaw_us",
                         "roll_norm", "pitch_norm", "throttle_norm", "yaw_norm"])
        print(f"Logging to {filename}")

    try:
        with serial.Serial(PORT, BAUD, timeout=1) as ser:
            time.sleep(1.5)
            ser.reset_input_buffer()

            while True:
                raw = ser.readline().decode("utf-8", errors="ignore").strip()
                if not raw:
                    continue

                match = LINE_PATTERN.search(raw)
                if not match:
                    continue

                ble_state = int(match.group(1))
                roll_us, pitch_us, throttle_us, yaw_us = map(int, match.groups()[1:])

                roll_n = normalize_centered(roll_us)
                pitch_n = normalize_centered(pitch_us)
                throttle_n = normalize_throttle(throttle_us)
                yaw_n = normalize_centered(yaw_us)

                print(
                    f"BLE:{ble_state} | "
                    f"PWM:[{roll_us:4d}, {pitch_us:4d}, {throttle_us:4d}, {yaw_us:4d}] | "
                    f"R:{roll_n:+.2f} P:{pitch_n:+.2f} T:{throttle_n:.2f} Y:{yaw_n:+.2f}"
                )

                if writer:
                    writer.writerow([
                        datetime.now().isoformat(timespec="milliseconds"),
                        ble_state, roll_us, pitch_us, throttle_us, yaw_us,
                        roll_n, pitch_n, throttle_n, yaw_n
                    ])
    except KeyboardInterrupt:
        print("\nStopped by user.")
    finally:
        if csv_file:
            csv_file.close()


if __name__ == "__main__":
    main()