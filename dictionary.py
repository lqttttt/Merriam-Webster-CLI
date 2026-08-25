import requests
import sys
import os

api_key = os.getenv("MW_API_KEY")
if not api_key:
    print("Error: MW_API_KEY environment variable not set. Please set MW_API_KEY and try again.")
    sys.exit(1)


def lookup(word):
    print("\n" + "=" * 60)
    print(f"Lookup: {word}")
    print("=" * 60)

    url = (
        f"https://www.dictionaryapi.com/api/v3/references/collegiate/json/"
        f"{word}?key={api_key}"
    )

    response = requests.get(url)
    data = response.json()

    if not data:
        print("No results found.")
        print("\n" + "=" * 60)
        return

    if isinstance(data[0], str):
        print("Word not found.")
        print("Did you mean:", ", ".join(data[:5]))
        print("\n" + "=" * 60)
        return

    for idx, entry in enumerate(data, start=1):
        print("\n" + "-" * 60)
        head = entry.get("meta", {}).get("id", "")
        pos = entry.get("fl", "")
        pos_str = f" ({pos})" if pos else ""
        print(f"Entry {idx}: {head}{pos_str}")
        print()

        definitions = entry.get("shortdef", [])

        if definitions:
            print("Definitions:")
            for i, definition in enumerate(definitions, start=1):
                print(f"  {i}. {definition}")
        else:
            print("No short definitions available.")

    print("\n" + "=" * 60)


# 如果命令行中提供了单词，直接查询
if len(sys.argv) > 1:
    word = " ".join(sys.argv[1:])
    lookup(word)

# 如果没有提供单词，进入连续查询模式
else:
    while True:
        word = input("\nEnter a word (or 'exit' to quit): ").strip()

        if word.lower() == "exit":
            print("Goodbye!")
            break

        if not word:
            continue

        lookup(word)