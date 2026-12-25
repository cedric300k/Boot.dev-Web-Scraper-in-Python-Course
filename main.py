import sys

def main():
    arguments = len(sys.argv)
    if arguments < 2:
        print("no website provided")
        sys.exit(1)
    elif arguments > 2:
        print("too many arguments provided")
        sys.exit(1)
    else:
        BASE_URL = sys.argv[1]
        print(f"starting crawl of: {BASE_URL}")

if __name__ == "__main__":
    main()
