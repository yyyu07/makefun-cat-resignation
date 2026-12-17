LINE = (
    "Effective immediately, I resign as your pet; the empty bowl and "
    "closed doors have made continued employment untenable."
)


def main():
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
