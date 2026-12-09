import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    temporary_path = output_path + ".tmp"
    with open(temporary_path, "w", encoding="utf-8", newline="\n") as output:
        output.write(
            "Sorry I'm late. My snooze button is a retry loop, "
            "and every retry succeeded, so I never got up.\n"
        )
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()
