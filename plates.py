def main():
    plate = str(input("Plate: "))
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    boo = True
    numbers = []
    for c in s:
        if c.isdigit():
            numbers.append(c)
    if not s[0:2].isalpha():
        boo = False
    if len(s) < 2 or len(s) > 6:
        boo = False
    if len(numbers) != 0 and numbers[0] == "0":
        boo = False
    if len(numbers) != 0 and s[-1:].isalpha():
        boo = False
    if len(numbers) != 0 and s[-1:].isdigit() and s[-2:-1].isalpha():
        boo = False
    if not s.isidentifier():
        boo = False
    return boo


if __name__ == "__main__":
    main()

