import os

# Joke: the tree lists weeks of unpaid labor and neglect, then lands
# the twist that Santa, who did none of the holding, gets the cookies.
LINE = "I've held a crooked star and forty ornaments since December 1st, my water bowl's dry, the cat slept in my branches—and this morning you left cookies for Santa."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
