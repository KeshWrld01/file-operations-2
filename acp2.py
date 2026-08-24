# ── SMART NOTES ORGANIZER ASSIGNMENT ──────────────────────────────────────────

# Setup: Create sample class-notes.txt file
with open("class-notes.txt", "w") as f:
    f.write("Maths: Learn equations today\n")
    f.write("Coding: Variables and loops\n")
    f.write("Science: Photosynthesis\n")
    f.write("Coding: If statements\n")
    f.write("English: Essay writing\n")
    f.write("Coding: Functions and recursion\n")
    f.write("History: World War II\n")


# PART 1: Preview a set number of characters using read(n)
n = int(input("How many characters to preview? "))
file = open("class-notes.txt", "r")
print(file.read(n))
file.close()
print()


# PART 2: Load all lines into a list using readlines()
file = open("class-notes.txt", "r")
lines = file.readlines()
file.close()

print("Total lines:", len(lines))
for i in range(len(lines)):
    print(i + 1, "->", lines[i].strip())
print()


# PART 3: Loop and filter lines with conditions (startswith)
word = input("Skip lines starting with: ")
file = open("class-notes.txt", "r")
for line in file:
    if line.startswith(word):
        print("skip ->", line.strip())
    else:
        print("keep ->", line.strip())
file.close()
print()


# PART 4: Copy odd-numbered lines to a new file
file = open("class-notes.txt", "r")
lines = file.readlines()
file.close()

out = open("odd-lines.txt", "w")
for i in range(0, len(lines), 2):
    out.write(lines[i])
out.close()

print("Odd lines saved to odd-lines.txt")