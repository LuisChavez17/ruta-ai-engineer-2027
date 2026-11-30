fname = input("Enter file name: ")
fh = open(fname)

for line in fh:
    line_clean = line.rstrip()
    print(line_clean.upper())


#Why do we use .rstrip()? Each line within a .txt file already ends with an invisible line break character (\n),
#  and the print() function adds another line break at the end. If you don't use .rstrip(),
#  the text will be printed with empty lines in the middle