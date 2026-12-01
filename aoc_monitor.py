import os
import shutil
import time
import threading
import difflib
from collections import defaultdict
import pyperclip
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# INSTALL REQUIREMENTS
# pip install watchdog pyperclip

HISTORY_DIR = "history"
WATCHED_EXTENSIONS = {".py", ".js", ".ts"}
LARGE_JUMP_THRESHOLD = 15  # Flag jumps of 15+ added lines in a single save

START_TIME = time.time()


def get_minutes_prefix() -> str:
    elapsed_minutes = int((time.time() - START_TIME) // 60)
    return f"{elapsed_minutes:03d}"


class CodeChangeHandler(FileSystemEventHandler):
    def __init__(self):
        self.last_saved = {}

    def on_modified(self, event):
        if event.is_directory:
            return

        filepath = event.src_path
        filename = os.path.basename(filepath)

        # Only track relevant source code files
        _, ext = os.path.splitext(filename)
        if ext.lower() not in WATCHED_EXTENSIONS:
            return

        # Debounce rapid duplicate save events from VS Code (within 1 second)
        now = time.time()
        if now - self.last_saved.get(filepath, 0) < 1.0:
            return
        self.last_saved[filepath] = now

        prefix = get_minutes_prefix()
        dest_path = os.path.join(HISTORY_DIR, f"{prefix}_{filename}")

        try:
            shutil.copy2(filepath, dest_path)
            print(f"[{prefix}m] Saved snapshot: {dest_path}")
        except Exception as e:
            print(f"Error copying {filepath}: {e}")


def watch_clipboard():
    last_clipboard = ""
    while True:
        try:
            current_clipboard = pyperclip.paste()
            if current_clipboard and current_clipboard != last_clipboard:
                last_clipboard = current_clipboard
                prefix = get_minutes_prefix()
                dest_path = os.path.join(HISTORY_DIR, f"{prefix}_clipboard.txt")

                with open(dest_path, "a", encoding="utf-8") as f:
                    f.write(f"\n--- Clipboard Entry at {time.strftime('%H:%M:%S')} ---\n")
                    f.write(current_clipboard + "\n")

                print(f"[{prefix}m] Logged clipboard ({len(current_clipboard)} chars)")
        except Exception:
            pass

        time.sleep(1.5)


def generate_diff_summary():
    if not os.path.exists(HISTORY_DIR):
        return

    snapshots_by_file = defaultdict(list)
    clipboard_events = []

    # Group history files chronologically
    for fname in sorted(os.listdir(HISTORY_DIR)):
        if fname == "summary_report.txt" or "_" not in fname:
            continue

        prefix, original_name = fname.split("_", 1)
        full_path = os.path.join(HISTORY_DIR, fname)

        if original_name == "clipboard.txt":
            with open(full_path, "r", encoding="utf-8") as f:
                content = f.read().strip()
                clipboard_events.append((prefix, len(content)))
        else:
            snapshots_by_file[original_name].append((prefix, full_path))

    report_lines = [
        "=== ADVENT OF CODE SESSION SUMMARY ===",
        f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}",
        f"Total Duration: {get_minutes_prefix()} minutes\n",
        "--- CLIPBOARD ACTIVITY ---",
    ]

    if not clipboard_events:
        report_lines.append("No clipboard activity recorded.")
    else:
        for minute, char_count in clipboard_events:
            flag = " [!] LARGE COPY/PASTE" if char_count > 200 else ""
            report_lines.append(f"  Minute {minute}: {char_count} characters logged{flag}")

    report_lines.append("\n--- CODE PROGRESSION & DIFFS ---")

    if not snapshots_by_file:
        report_lines.append("No code snapshots recorded.")

    for original_name, versions in snapshots_by_file.items():
        report_lines.append(f"\nFile: {original_name} ({len(versions)} snapshots)")
        prev_lines = []

        for minute, path in versions:
            with open(path, "r", encoding="utf-8") as f:
                curr_lines = f.readlines()

            diff = list(difflib.unified_diff(prev_lines, curr_lines, lineterm=""))
            # Count added and removed lines (excluding +++ / --- diff headers)
            added = sum(1 for line in diff if line.startswith("+") and not line.startswith("+++"))
            removed = sum(1 for line in diff if line.startswith("-") and not line.startswith("---"))

            flag = f" [!] LARGE JUMP (+{added} lines)" if added >= LARGE_JUMP_THRESHOLD else ""
            report_lines.append(
                f"  Minute {minute}: total {len(curr_lines)} lines (+{added} / -{removed}){flag}"
            )
            prev_lines = curr_lines

    report_text = "\n".join(report_lines)
    report_path = os.path.join(HISTORY_DIR, "summary_report.txt")

    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_text + "\n")

    print("\n" + report_text)
    print(f"\nFull report saved to: {report_path}")


if __name__ == "__main__":
    os.makedirs(HISTORY_DIR, exist_ok=True)

    clipboard_thread = threading.Thread(target=watch_clipboard, daemon=True)
    clipboard_thread.start()

    event_handler = CodeChangeHandler()
    observer = Observer()
    # recursive=False watches ONLY the current directory
    observer.schedule(event_handler, path=".", recursive=False)
    observer.start()

    print(f"Monitoring current directory only. Saving snapshots to ./{HISTORY_DIR}/")
    print("Press Ctrl+C to stop and generate diff summary.\n")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\nStopping monitor and analyzing snapshots...")
        generate_diff_summary()
    observer.join()
