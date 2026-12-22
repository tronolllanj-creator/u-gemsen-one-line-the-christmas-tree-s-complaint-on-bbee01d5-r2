import os

TEXT = "I spent four weeks holding a collection of terrifying glass clowns in my branches, and now they are talking about feeding me to the municipal woodchipper."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = ''.join([TEXT, chr(10)])
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Invalid content")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    print(path)
    print(len(content))


if __name__ == "__main__":
    main()
